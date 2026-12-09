

from pathlib import Path
import argparse
import csv
import math
import re
import shutil
import subprocess
import sys
from datetime import datetime






ROOT = Path(__file__).resolve().parent.parent

TEMPLATE = (
    ROOT
    / "02_Design_Study"
    / "HVAC_duct_Q0p6_D0p30"
)

AUTO_ROOT = ROOT / "08_Automation"
CASE_ROOT = AUTO_ROOT / "Cases"

RESULT_LOG = ROOT / "04_Results/AUTOMATION_RUN_LOG.csv"

DUCT_SIZES = [0.20, 0.25, 0.30, 0.35, 0.40]

Q = 0.6
RHO = 1.2
MU = 1.81e-5
TURB_INTENSITY = 0.05
CMU = 0.09

L_DOMAIN = 20.0
L_MEASURE = 5.0

NY = 32
NZ = 32

NPROC = 8






def run_command(cmd, cwd, log_file=None, check=True):
    """
    Run a shell command in a case directory.
    """
    print(f"    $ {cmd}")

    if log_file:
        log_path = cwd / log_file
        with log_path.open("w") as f:
            result = subprocess.run(
                cmd,
                cwd=cwd,
                shell=True,
                stdout=f,
                stderr=subprocess.STDOUT,
                text=True,
            )
    else:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            shell=True,
            text=True,
        )

    if check and result.returncode != 0:
        raise RuntimeError(
            f"Command failed in {cwd}:\n{cmd}"
        )

    return result.returncode


def case_name(D):
    tag = f"{D:.2f}".replace(".", "p")
    return f"HVAC_auto_Q0p6_D{tag}"


def case_path(D):
    return CASE_ROOT / case_name(D)


def latest_numeric_time(case):
    times = []

    for p in case.iterdir():
        if (
            p.is_dir()
            and p.name != "0"
            and re.fullmatch(r"\d+(?:\.\d+)?", p.name)
        ):
            times.append(float(p.name))

    if not times:
        return None

    return max(times)


def read_last_numeric_row(path):
    if not path.is_file():
        return None

    rows = []

    for line in path.read_text().splitlines():
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        parts = line.split()

        try:
            values = [float(x) for x in parts]
        except ValueError:
            continue

        rows.append(values)

    return rows[-1] if rows else None






def parameters(D):
    area = D**2
    U = Q / area

    Re = RHO * U * D / MU

    k = 1.5 * (U * TURB_INTENSITY)**2

    turbulence_length = 0.07 * D

    epsilon = (
        CMU**0.75
        * k**1.5
        / turbulence_length
    )







    nx_target = 288.0 / D
    nx = max(
        8,
        int(round(nx_target / 8.0)) * 8
    )

    cells = nx * NY * NZ

    return {
        "D": D,
        "half_D": D / 2.0,
        "area": area,
        "U": U,
        "Re": Re,
        "k": k,
        "epsilon": epsilon,
        "length_scale": turbulence_length,
        "Nx": nx,
        "Ny": NY,
        "Nz": NZ,
        "cells": cells,
    }






def replace_required(text, pattern, repl, description):
    new_text, count = re.subn(
        pattern,
        repl,
        text,
        flags=re.MULTILINE | re.DOTALL,
    )

    if count == 0:
        raise RuntimeError(
            f"Could not modify {description}"
        )

    return new_text


def modify_block_mesh(path, p):
    text = path.read_text()

    h = p["half_D"]
    nx = p["Nx"]


    vertices = f"""vertices
(
    (0     {-h:.8g}   {-h:.8g})   // 0
    (20    {-h:.8g}   {-h:.8g})   // 1
    (20     {h:.8g}   {-h:.8g})   // 2
    (0      {h:.8g}   {-h:.8g})   // 3

    (0     {-h:.8g}    {h:.8g})   // 4
    (20    {-h:.8g}    {h:.8g})   // 5
    (20     {h:.8g}    {h:.8g})   // 6
    (0      {h:.8g}    {h:.8g})   // 7
);"""

    text = replace_required(
        text,
        r"vertices\s*\(.*?\);",
        vertices,
        "blockMesh vertices",
    )

    text = replace_required(
        text,
        r"\(\s*\d+\s+32\s+32\s*\)",
        f"({nx} 32 32)",
        "block cell counts",
    )

    path.write_text(text)


def modify_U(path, U):
    text = path.read_text()

    text = replace_required(
        text,
        r"internalField\s+uniform\s+\([^)]+\);",
        f"internalField   uniform ({U:.10g} 0 0);",
        "U internalField",
    )

    text = replace_required(
        text,
        r"value\s+uniform\s+\([^)]+\);",
        f"value           uniform ({U:.10g} 0 0);",
        "U inlet value",
    )

    path.write_text(text)


def modify_k(path, k):
    text = path.read_text()

    text = replace_required(
        text,
        r"internalField\s+uniform\s+[-+0-9.eE]+;",
        f"internalField   uniform {k:.10g};",
        "k internalField",
    )


    text = re.sub(
        r"(intensity\s+0\.05;\s*"
        r"value\s+uniform\s+)[-+0-9.eE]+;",
        rf"\g<1>{k:.10g};",
        text,
        flags=re.MULTILINE,
    )

    path.write_text(text)


def modify_epsilon(path, epsilon):
    text = path.read_text()

    text = replace_required(
        text,
        r"internalField\s+uniform\s+[-+0-9.eE]+;",
        f"internalField   uniform {epsilon:.10g};",
        "epsilon internalField",
    )



    text = re.sub(
        r"value\s+uniform\s+[-+0-9.eE]+;",
        f"value           uniform {epsilon:.10g};",
        text,
    )

    path.write_text(text)






def ignore_template_items(directory, names):
    ignored = set()

    for name in names:

        if re.fullmatch(r"processor\d+", name):
            ignored.add(name)
            continue


        if re.fullmatch(r"\d+(?:\.\d+)?", name) and name != "0":
            ignored.add(name)
            continue

        if name in {
            "postProcessing",
            "CFD_view.foam",
        }:
            ignored.add(name)
            continue

        if name.startswith("log."):
            ignored.add(name)
            continue

    return ignored


def generate_case(D, overwrite=False):
    p = parameters(D)

    dst = case_path(D)

    if dst.exists():
        if not overwrite:
            print(
                f"  EXISTS: {dst.name} "
                "(use --overwrite to regenerate)"
            )
            return p

        shutil.rmtree(dst)

    shutil.copytree(
        TEMPLATE,
        dst,
        ignore=ignore_template_items,
    )


    poly_mesh = dst / "constant/polyMesh"
    if poly_mesh.exists():
        shutil.rmtree(poly_mesh)

    modify_block_mesh(
        dst / "system/blockMeshDict",
        p,
    )

    modify_U(
        dst / "0/U",
        p["U"],
    )

    modify_k(
        dst / "0/k",
        p["k"],
    )

    modify_epsilon(
        dst / "0/epsilon",
        p["epsilon"],
    )


    metadata = dst / "AUTOMATION_PARAMETERS.txt"

    metadata.write_text(
        "\n".join(
            [
                f"D_m={p['D']:.6g}",
                f"area_m2={p['area']:.10g}",
                f"Q_m3_s={Q:.10g}",
                f"U_m_s={p['U']:.10g}",
                f"Re={p['Re']:.10g}",
                f"turbulence_intensity={TURB_INTENSITY}",
                f"k_m2_s2={p['k']:.10g}",
                f"length_scale_m={p['length_scale']:.10g}",
                f"epsilon_m2_s3={p['epsilon']:.10g}",
                f"Nx={p['Nx']}",
                f"Ny={p['Ny']}",
                f"Nz={p['Nz']}",
                f"cells={p['cells']}",
                f"computational_length_m={L_DOMAIN}",
                f"measurement_length_m={L_MEASURE}",
            ]
        )
        + "\n"
    )

    print(
        f"  GENERATED: {dst.name} | "
        f"U={p['U']:.5f} m/s | "
        f"N=({p['Nx']} {NY} {NZ}) | "
        f"cells={p['cells']:,}"
    )

    return p


def generate_all(overwrite=False):
    CASE_ROOT.mkdir(parents=True, exist_ok=True)

    print("\nGenerating parametric OpenFOAM cases:\n")

    for D in DUCT_SIZES:
        generate_case(D, overwrite=overwrite)






def textual_case_check(D):
    p = parameters(D)
    case = case_path(D)

    errors = []

    required = [
        case / "0/U",
        case / "0/p",
        case / "0/k",
        case / "0/epsilon",
        case / "0/nut",
        case / "constant/transportProperties",
        case / "constant/turbulenceProperties",
        case / "system/blockMeshDict",
        case / "system/controlDict",
        case / "system/fvSchemes",
        case / "system/fvSolution",
        case / "system/decomposeParDict",
    ]

    for item in required:
        if not item.is_file():
            errors.append(
                f"Missing {item.relative_to(case)}"
            )

    if errors:
        return False, errors


    q_check = p["U"] * p["area"]

    if not math.isclose(
        q_check,
        Q,
        rel_tol=1e-10,
        abs_tol=1e-12,
    ):
        errors.append(
            f"Flow-rate mismatch: {q_check}"
        )

    return len(errors) == 0, errors


def check_all(run_openfoam_check=True):
    print("\nChecking generated cases:\n")

    for D in DUCT_SIZES:
        case = case_path(D)

        if not case.is_dir():
            print(
                f"  MISSING: {case.name}; "
                "run --generate first"
            )
            continue

        ok, errors = textual_case_check(D)

        if not ok:
            print(f"  FAIL: {case.name}")
            for err in errors:
                print(f"       {err}")
            continue

        print(f"  INPUTS OK: {case.name}")

        if run_openfoam_check:
            try:
                run_command(
                    "blockMesh",
                    case,
                    "log.blockMesh.auto",
                )

                run_command(
                    "checkMesh",
                    case,
                    "log.checkMesh.auto",
                )

                print("       blockMesh/checkMesh: PASS")

            except Exception as e:
                print(f"       blockMesh/checkMesh: FAIL")
                print(f"       {e}")






def run_case(D):
    case = case_path(D)

    if not case.is_dir():
        raise RuntimeError(
            f"{case.name} does not exist. "
            "Run --generate first."
        )

    print(f"\n=== RUNNING {case.name} ===")


    if not (case / "constant/polyMesh").is_dir():
        run_command(
            "blockMesh",
            case,
            "log.blockMesh.auto",
        )

    run_command(
        "checkMesh",
        case,
        "log.checkMesh.auto",
    )


    for p in case.glob("processor*"):
        if p.is_dir():
            shutil.rmtree(p)

    run_command(
        "decomposePar -force",
        case,
        "log.decomposePar.auto",
    )

    solver_cmd = (
        f"mpirun -np {NPROC} "
        "simpleFoam -parallel"
    )

    rc = run_command(
        solver_cmd,
        case,
        "log.simpleFoam.auto",
        check=False,
    )

    if rc != 0:
        print("    Solver returned a non-zero status.")
        return False

    run_command(
        "reconstructPar -latestTime",
        case,
        "log.reconstructPar.auto",
    )

    return True


def run_all():
    for D in DUCT_SIZES:
        success = run_case(D)

        if not success:
            print(
                f"\nStopping batch after failure "
                f"for D={D:.2f} m."
            )
            break






def postprocess_case(D):
    case = case_path(D)

    latest = latest_numeric_time(case)

    if latest is None:
        print(
            f"  NO RECONSTRUCTED RESULT: "
            f"{case.name}"
        )
        return None

    functions = [
        "pAvg_x15",
        "UAvg_x15",
    ]

    for function in functions:
        dict_path = case / f"system/{function}"

        if not dict_path.is_file():
            print(
                f"  NOTE: {case.name} has no "
                f"system/{function}; skipping."
            )
            continue

        run_command(
            f"simpleFoam -postProcess "
            f"-func {function} -latestTime",
            case,
            f"log.postProcess.{function}.auto",
            check=False,
        )


    run_command(
        "simpleFoam -postProcess "
        "-func yPlus -latestTime",
        case,
        "log.postProcess.yPlus.auto",
        check=False,
    )

    return latest


def find_latest_result_file(base):
    if not base.is_dir():
        return None

    candidates = list(
        base.glob("*/surfaceFieldValue.dat")
    )

    if not candidates:
        return None

    def numeric_parent(path):
        try:
            return float(path.parent.name)
        except ValueError:
            return -1.0

    return max(
        candidates,
        key=numeric_parent,
    )


def collect_case_result(D):
    p = parameters(D)
    case = case_path(D)

    latest = latest_numeric_time(case)

    pfile = find_latest_result_file(
        case / "postProcessing/pAvg_x15"
    )

    pkin = None
    delta_p = None
    gradient = None
    fan_power = None
    annual_energy = None

    if pfile:
        row = read_last_numeric_row(pfile)

        if row and len(row) >= 2:
            pkin = row[1]


            delta_p = RHO * pkin

            gradient = delta_p / L_MEASURE

            fan_power = (
                Q * delta_p / 0.65
            )

            annual_energy = (
                fan_power
                * 4000.0
                / 1000.0
            )

    return {
        "duct_side_m": D,
        "area_m2": p["area"],
        "bulk_velocity_m_s": p["U"],
        "reynolds_number": p["Re"],
        "k_m2_s2": p["k"],
        "epsilon_m2_s3": p["epsilon"],
        "nx": p["Nx"],
        "ny": p["Ny"],
        "nz": p["Nz"],
        "mesh_cells": p["cells"],
        "latest_reconstructed_time": (
            "" if latest is None else latest
        ),
        "p_x15_kinematic_m2_s2": (
            "" if pkin is None else pkin
        ),
        "delta_p_5m_pa": (
            "" if delta_p is None else delta_p
        ),
        "pressure_gradient_pa_m": (
            "" if gradient is None else gradient
        ),
        "fan_power_w": (
            "" if fan_power is None else fan_power
        ),
        "annual_energy_kwh": (
            "" if annual_energy is None else annual_energy
        ),
        "case_path": str(
            case.relative_to(ROOT)
        ),
    }


def write_run_log():
    rows = [
        collect_case_result(D)
        for D in DUCT_SIZES
    ]

    RESULT_LOG.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fields = list(rows[0].keys())

    with RESULT_LOG.open(
        "w",
        newline="",
    ) as f:
        writer = csv.DictWriter(
            f,
            fieldnames=fields,
        )
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"\nAutomation log written:\n"
        f"  {RESULT_LOG.relative_to(ROOT)}"
    )


def postprocess_all():
    print("\nPost-processing automated cases:\n")

    for D in DUCT_SIZES:
        case = case_path(D)

        if not case.is_dir():
            print(f"  MISSING: {case.name}")
            continue

        print(f"\n=== POST-PROCESS {case.name} ===")
        postprocess_case(D)

    write_run_log()






def print_manifest():
    print("\nPARAMETRIC STUDY MANIFEST")
    print("-" * 94)

    print(
        f"{'D (m)':>6} "
        f"{'Area':>10} "
        f"{'U (m/s)':>10} "
        f"{'Re':>12} "
        f"{'k':>12} "
        f"{'epsilon':>12} "
        f"{'Nx':>6} "
        f"{'Cells':>12}"
    )

    print("-" * 94)

    for D in DUCT_SIZES:
        p = parameters(D)

        print(
            f"{D:6.2f} "
            f"{p['area']:10.4f} "
            f"{p['U']:10.4f} "
            f"{p['Re']:12.0f} "
            f"{p['k']:12.6f} "
            f"{p['epsilon']:12.6f} "
            f"{p['Nx']:6d} "
            f"{p['cells']:12,d}"
        )

    print()
    print(
        "Computational domain: "
        "20 m = 15 m development + "
        "5 m measurement section"
    )

    print(
        f"Fixed design airflow: Q = {Q} m^3/s"
    )

    print(
        "Turbulence inlet assumptions: "
        "I = 5%, l = 0.07D"
    )

    print(
        f"Parallel execution: {NPROC} MPI ranks"
    )






def main():
    parser = argparse.ArgumentParser(
        description=(
            "Automate generation, checking, execution "
            "and post-processing of the HVAC duct "
            "parametric OpenFOAM study."
        )
    )

    parser.add_argument(
        "--manifest",
        action="store_true",
        help="Print calculated parameters only.",
    )

    parser.add_argument(
        "--generate",
        action="store_true",
        help="Generate the five OpenFOAM cases.",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help=(
            "Allow --generate to replace previously "
            "generated automation cases."
        ),
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help=(
            "Run input checks, blockMesh and checkMesh "
            "for generated cases."
        ),
    )

    parser.add_argument(
        "--run",
        action="store_true",
        help=(
            "Run all generated CFD cases in parallel."
        ),
    )

    parser.add_argument(
        "--postprocess",
        action="store_true",
        help=(
            "Run post-processing and write automation "
            "result CSV."
        ),
    )

    parser.add_argument(
        "--run-case",
        type=float,
        choices=DUCT_SIZES,
        metavar="D",
        help=(
            "Run one generated duct case only. "
            "Example: --run-case 0.40"
        ),
    )

    parser.add_argument(
        "--postprocess-case",
        type=float,
        choices=DUCT_SIZES,
        metavar="D",
        help=(
            "Post-process one generated duct case only. "
            "Example: --postprocess-case 0.40"
        ),
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help=(
            "Generate, check, run and post-process "
            "the complete study."
        ),
    )

    args = parser.parse_args()

    if not TEMPLATE.is_dir():
        raise RuntimeError(
            f"Template case not found:\n{TEMPLATE}"
        )

    if not any(
        [
            args.manifest,
            args.generate,
            args.check,
            args.run,
            args.postprocess,
            args.run_case is not None,
            args.postprocess_case is not None,
            args.all,
        ]
    ):
        parser.print_help()
        return

    if args.manifest:
        print_manifest()

    if args.all:
        generate_all(
            overwrite=args.overwrite
        )
        check_all(
            run_openfoam_check=True
        )
        run_all()
        postprocess_all()
        return

    if args.generate:
        generate_all(
            overwrite=args.overwrite
        )

    if args.check:
        check_all(
            run_openfoam_check=True
        )

    if args.run:
        run_all()

    if args.run_case is not None:
        run_case(args.run_case)

    if args.postprocess:
        postprocess_all()

    if args.postprocess_case is not None:
        print(
            f"\n=== POST-PROCESS "
            f"{case_name(args.postprocess_case)} ==="
        )
        postprocess_case(args.postprocess_case)
        write_run_log()


if __name__ == "__main__":
    main()
