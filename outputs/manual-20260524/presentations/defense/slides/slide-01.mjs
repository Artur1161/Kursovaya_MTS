export async function slide01(presentation, ctx) {
  const { panel, column, text, rule } = ctx.artifact;
  const slide = presentation.slides.add();
  slide.background.fill = "#f5f2ea";
  slide.compose(
    panel(
      { width: "fill", height: "fill", padding: 40 },
      column(
        { width: "fill", gap: 24 },
        [
          text("Проверка кириллицы", {
            style: "font: 40px Aptos Display; weight: 700; color: #111111",
          }),
          rule({ width: 1160, weight: 4, stroke: "#d52b1e" }),
          text("Если этот слайд отображается нормально, финальный PPTX можно собирать в UTF-8.", {
            style: "font: 22px Aptos; color: #444444",
            width: 1120,
          }),
        ],
      ),
    ),
  );
  return slide;
}
