from pathlib import Path

from flask_frozen import Freezer

from app import BASE_DIR, app, load_site_data

freezer = Freezer(app)


@freezer.register_generator
def not_found_page():
    yield {}


def main() -> None:
    freezer.freeze()

    build_dir = Path(app.config["FREEZER_DESTINATION"])
    if not build_dir.is_absolute():
        build_dir = BASE_DIR / build_dir

    # Tell GitHub Pages to serve files directly without Jekyll processing.
    (build_dir / ".nojekyll").write_text("", encoding="utf-8")

    # Optional custom domain support driven by data/site.json.
    domain = load_site_data().get("domain", "").strip()
    cname_path = build_dir / "CNAME"
    if domain:
        cname_path.write_text(f"{domain}\n", encoding="utf-8")
    elif cname_path.exists():
        cname_path.unlink()

    files = sorted(
        p.relative_to(build_dir).as_posix()
        for p in build_dir.rglob("*")
        if p.is_file()
    )
    print(f"Frozen {len(files)} files to {build_dir}:")
    for rel_path in files:
        print(f"  - {rel_path}")


if __name__ == "__main__":
    main()
