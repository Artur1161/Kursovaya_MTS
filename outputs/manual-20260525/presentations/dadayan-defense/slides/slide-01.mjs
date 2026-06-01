import { addFooter, addPanel, addPill, palette, project } from "./common.mjs";

export async function slide01(presentation, ctx) {
  const slide = presentation.slides.add();
  slide.background.fill = palette.paper;

  ctx.addShape(slide, {
    x: 48,
    y: 44,
    w: 14,
    h: 170,
    fill: palette.accent,
    line: ctx.line(palette.accent, 0),
  });

  ctx.addText(slide, {
    x: 84,
    y: 44,
    w: 770,
    h: 28,
    text: "Защита курсового проекта",
    fontSize: 16,
    color: palette.accent,
    bold: true,
  });

  ctx.addText(slide, {
    x: 84,
    y: 92,
    w: 790,
    h: 208,
    text: project.title,
    fontSize: 32,
    color: palette.text,
    bold: true,
    face: ctx.fonts.title,
  });

  ctx.addText(slide, {
    x: 84,
    y: 310,
    w: 720,
    h: 56,
    text: project.topicLine,
    fontSize: 22,
    color: palette.muted,
  });

  addPill(ctx, slide, { x: 84, y: 396, w: 126, text: "Python" });
  addPill(ctx, slide, { x: 224, y: 396, w: 136, text: "Tkinter" });
  addPill(ctx, slide, { x: 374, y: 396, w: 122, text: "SQLite" });

  addPanel(ctx, slide, {
    x: 898,
    y: 52,
    w: 290,
    h: 574,
    fill: palette.card,
  });

  ctx.addText(slide, {
    x: 924,
    y: 84,
    w: 238,
    h: 20,
    text: "Исполнитель",
    fontSize: 14,
    color: palette.muted,
  });
  ctx.addText(slide, {
    x: 924,
    y: 110,
    w: 238,
    h: 64,
    text: project.student,
    fontSize: 23,
    color: palette.text,
    bold: true,
  });

  ctx.addText(slide, {
    x: 924,
    y: 208,
    w: 238,
    h: 20,
    text: "Группа",
    fontSize: 14,
    color: palette.muted,
  });
  ctx.addText(slide, {
    x: 924,
    y: 234,
    w: 238,
    h: 32,
    text: project.group,
    fontSize: 22,
    color: palette.text,
    bold: true,
  });

  ctx.addText(slide, {
    x: 924,
    y: 302,
    w: 238,
    h: 20,
    text: "Руководитель",
    fontSize: 14,
    color: palette.muted,
  });
  ctx.addText(slide, {
    x: 924,
    y: 328,
    w: 238,
    h: 72,
    text: project.supervisor,
    fontSize: 22,
    color: palette.text,
    bold: true,
  });

  ctx.addText(slide, {
    x: 924,
    y: 506,
    w: 238,
    h: 20,
    text: "Год защиты",
    fontSize: 14,
    color: palette.muted,
  });
  ctx.addText(slide, {
    x: 924,
    y: 532,
    w: 238,
    h: 36,
    text: project.year,
    fontSize: 28,
    color: palette.accent,
    bold: true,
    face: ctx.fonts.title,
  });

  addFooter(ctx, slide, "Источник: пояснительная записка и исходные материалы курсового проекта.");
  return slide;
}

