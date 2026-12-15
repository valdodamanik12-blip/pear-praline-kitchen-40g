import os

ENTRY = """Sweet Life, Kitchen Batch — original inspired-by La Vie Est Belle perfume: 40.0 g, 18% oils (skin-safe fragrance oils).
Top: pear 0.8 g, blackcurrant 0.6 g. Heart: iris 1.2 g, jasmine 0.9 g, orange blossom 0.7 g. Base: praline 1.4 g, vanilla 0.9 g, patchouli 0.4 g, tonka bean 0.3 g. Perfumer's alcohol 32.8 g. Total 40.0 g.
1) Tare a glass beaker on a 0.1 g scale. Add base oils, then heart, then top, taring between each.
2) Swirl 30 seconds; rest 10 minutes so praline-vanilla anchors powdery iris, pear-blackcurrant bright on top.
3) Add alcohol slowly, swirl until clear, funnel into a dark spray bottle, label it.
4) Macerate 14 days in a dark cupboard, shaking gently daily in week one.
Patch test first: spray your inner elbow, wait 24 hours, and skip it if skin stings, itches or reddens."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
