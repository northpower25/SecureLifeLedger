import importlib.util
import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "build_sqlcipher_python.py"
SPEC = importlib.util.spec_from_file_location("build_sqlcipher_python", SCRIPT)
assert SPEC and SPEC.loader
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


def test_build_environment_diagnostics_report_missing_build_dependencies(monkeypatch):
    monkeypatch.setenv("VIRTUAL_ENV", "C:/temporary/python")
    def missing_distribution(_):
        raise builder.importlib.metadata.PackageNotFoundError()

    monkeypatch.setattr(builder.importlib.metadata, "version", missing_distribution)
    monkeypatch.setattr(builder.importlib.util, "find_spec", lambda _: None)

    diagnostics = builder._python_environment_diagnostics()

    assert f"Python executable: {sys.executable}" in diagnostics
    assert "Virtual environment: C:/temporary/python" in diagnostics
    assert "Build dependency setuptools: MISSING; module: MISSING" in diagnostics
    assert "Build dependency wheel: MISSING; module: MISSING" in diagnostics


def test_pip_wheel_output_is_written_to_build_log(tmp_path, monkeypatch):
    log_path = tmp_path / "sqlcipher-build.log"
    monkeypatch.setenv("LIFELEDGER_SQLCIPHER_BUILD_LOG", str(log_path))

    try:
        builder._run_logged(
            [
                sys.executable,
                "-c",
                "import sys; print('stdout detail'); print('stderr detail', file=sys.stderr); sys.exit(1)",
            ]
        )
    except subprocess.CalledProcessError as error:
        assert error.returncode == 1
    else:
        raise AssertionError("The failed build command must raise.")

    assert "stdout detail" in log_path.read_text(encoding="utf-8")
    assert "stderr detail" in log_path.read_text(encoding="utf-8")
