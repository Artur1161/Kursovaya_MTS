import { addBaseSlide, addBulletText, addPanel, addPanelTitle, addStatCard, facts, palette, paths } from "./common.mjs";

export async function slide07(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Отчетность и результаты проверки",
    source: "Источник: окно отчетов приложения и результаты smoke-test восстановленного проекта.",
  });

  addPanel(ctx, slide, { x: 48, y: 160, w: 650, h: 382 });
  addPanelTitle(ctx, slide, { x: 74, y: 184, w: 590, text: "Окно отчетов" });
  await ctx.addImage(slide, {
    path: paths.reportsWindow,
    x: 74,
    y: 220,
    w: 598,
    h: 292,
    fit: "contain",
    alt: "Окно отчетов",
  });

  addPanel(ctx, slide, { x: 726, y: 160, w: 506, h: 180, fill: palette.soft, lineFill: palette.soft });
  addPanelTitle(ctx, slide, { x: 754, y: 184, w: 446, text: "Что получает пользователь" });
  addBulletText(ctx, slide, {
    x: 754,
    y: 226,
    w: 446,
    h: 94,
    lines: [
      "сводку по заявкам за выбранный период и по статусам;",
      "выгрузку отчета для дальнейшей работы в табличном виде;",
      "инструмент контроля динамики обращений отдела продаж;",
    ],
    fontSize: 18,
  });

  addStatCard(ctx, slide, { x: 726, y: 370, w: 154, h: 100, value: facts.requests, label: "заявки в smoke-test" });
  addStatCard(ctx, slide, { x: 902, y: 370, w: 154, h: 100, value: facts.history, label: "записей истории" });
  addStatCard(ctx, slide, { x: 1078, y: 370, w: 154, h: 100, value: facts.clients, label: "клиентов в БД" });

  addPanel(ctx, slide, { x: 726, y: 494, w: 506, h: 118 });
  addPanelTitle(ctx, slide, { x: 754, y: 518, w: 446, text: "Технический итог" });
  ctx.addText(slide, {
    x: 754,
    y: 556,
    w: 446,
    h: 32,
    text: "Приложение, база данных и экран отчетов восстановлены и доступны для демонстрации на защите.",
    fontSize: 18,
    color: palette.text,
    bold: true,
  });

  return slide;
}

