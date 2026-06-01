import { addBaseSlide, addBulletText, addPanel, addPanelTitle, palette } from "./common.mjs";

function addStep(ctx, slide, x, y, number, text) {
  addPanel(ctx, slide, { x, y, w: 504, h: 54, fill: palette.card });
  ctx.addShape(slide, {
    x: x + 14,
    y: y + 11,
    w: 32,
    h: 32,
    fill: palette.accent,
    line: ctx.line(palette.accent, 0),
  });
  ctx.addText(slide, {
    x: x + 14,
    y: y + 18,
    w: 32,
    h: 16,
    text: String(number),
    fontSize: 15,
    color: "#ffffff",
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: x + 60,
    y: y + 15,
    w: 426,
    h: 24,
    text,
    fontSize: 20,
    color: palette.text,
  });
}

export async function slide04(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Логика решения и состав системы",
    source: "Источник: проектирование CRM Lite и диаграммы архитектуры приложения.",
  });

  addPanel(ctx, slide, { x: 48, y: 154, w: 534, h: 458 });
  addPanelTitle(ctx, slide, { x: 76, y: 178, w: 470, text: "Жизненный цикл заявки" });
  addStep(ctx, slide, 64, 226, 1, "прием обращения и выбор канала поступления");
  addStep(ctx, slide, 64, 292, 2, "регистрация клиента и создание карточки заявки");
  addStep(ctx, slide, 64, 358, 3, "назначение услуги, приоритета и ответственного");
  addStep(ctx, slide, 64, 424, 4, "изменение статуса с записью в историю обработки");
  addStep(ctx, slide, 64, 490, 5, "добавление комментариев по ходу сопровождения");
  addStep(ctx, slide, 64, 556, 6, "формирование отчетов и выгрузка результата");

  addPanel(ctx, slide, { x: 612, y: 154, w: 620, h: 244 });
  addPanelTitle(ctx, slide, { x: 640, y: 178, w: 560, text: "Архитектура приложения" });
  addPanel(ctx, slide, { x: 662, y: 218, w: 116, h: 56, fill: palette.soft, lineFill: palette.accent });
  addPanel(ctx, slide, { x: 826, y: 218, w: 146, h: 56, fill: palette.card, lineFill: palette.line });
  addPanel(ctx, slide, { x: 1006, y: 218, w: 172, h: 56, fill: palette.card, lineFill: palette.line });
  addPanel(ctx, slide, { x: 826, y: 308, w: 146, h: 56, fill: palette.card, lineFill: palette.line });
  addPanel(ctx, slide, { x: 1006, y: 308, w: 172, h: 56, fill: palette.soft, lineFill: palette.accent });

  ctx.addText(slide, {
    x: 662,
    y: 235,
    w: 116,
    h: 20,
    text: "Настройки",
    fontSize: 18,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 826,
    y: 235,
    w: 146,
    h: 20,
    text: "Tkinter UI",
    fontSize: 18,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 1006,
    y: 235,
    w: 172,
    h: 20,
    text: "Сервисный слой",
    fontSize: 18,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 826,
    y: 325,
    w: 146,
    h: 20,
    text: "Репозитории",
    fontSize: 18,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 1006,
    y: 325,
    w: 172,
    h: 20,
    text: "SQLite",
    fontSize: 18,
    color: palette.text,
    bold: true,
    align: "center",
  });

  ctx.addText(slide, {
    x: 780,
    y: 235,
    w: 36,
    h: 18,
    text: "->",
    fontSize: 20,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 972,
    y: 235,
    w: 26,
    h: 18,
    text: "->",
    fontSize: 20,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 972,
    y: 325,
    w: 26,
    h: 18,
    text: "->",
    fontSize: 20,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 902,
    y: 280,
    w: 18,
    h: 20,
    text: "|",
    fontSize: 26,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 780,
    y: 272,
    w: 120,
    h: 18,
    text: "cfg -> UI",
    fontSize: 14,
    color: palette.muted,
    align: "center",
  });
  ctx.addText(slide, {
    x: 780,
    y: 342,
    w: 120,
    h: 18,
    text: "CRUD",
    fontSize: 14,
    color: palette.muted,
    align: "center",
  });
  ctx.addText(slide, {
    x: 1008,
    y: 280,
    w: 168,
    h: 18,
    text: "бизнес-правила",
    fontSize: 14,
    color: palette.muted,
    align: "center",
  });

  addPanel(ctx, slide, { x: 612, y: 420, w: 620, h: 192 });
  addPanelTitle(ctx, slide, { x: 640, y: 444, w: 560, text: "Ключевые компоненты" });
  addBulletText(ctx, slide, {
    x: 640,
    y: 486,
    w: 560,
    h: 100,
    lines: [
      "интерфейс Tkinter: главное окно, форма заявки, окно отчетов;",
      "слой репозиториев и сервисов: операции с данными и отчетностью;",
      "локальная база SQLite: хранение заявок, клиентов, справочников и истории;",
    ],
    fontSize: 20,
  });

  return slide;
}
