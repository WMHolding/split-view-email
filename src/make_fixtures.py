"""Write every fixture as an .eml file. Usage: python src/make_fixtures.py"""
import pathlib

from fixtures import FIXTURES

TARGET = pathlib.Path(__file__).parents[1] / "data" / "eml"

if __name__ == "__main__":
    TARGET.mkdir(parents=True, exist_ok=True)
    for name, build in FIXTURES.items():
        (TARGET / f"{name}.eml").write_bytes(build().as_bytes())
