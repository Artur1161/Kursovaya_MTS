import { addBaseSlide, addBulletText, addPanel, addPanelTitle, palette } from "./common.mjs";

export async function slide03(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Цель и задачи проекта",
    source: "Источник: задание на курсовой проект и утвержденный план работы.",
  });

  addPanel(ctx, slide, { x: 48, y: 164, w: 420, h: 400, fill: palette.soft, lineFill: palette.soft });
  addPanelTitle(ctx, slide, { x: 76, y: 194, w: 360, text: "Цель" });
  ctx.addText(slide, {
    x: 76,
    y: 238,
    w: 336,
    h: 272,
    text: "Разработать настольное приложение на Python с графическим интерфейсом и локальной базой SQLite для учета, сопровождения и анализа клиентских заявок отдела продаж.",
    fontSize: 26,
    color: palette.text,
    bold: true,
  });

  addPanel(ctx, slide, { x: 502, y: 164, w: 730, h: 400 });
  addPanelTitle(ctx, slide, { x: 530, y: 194, w: 650, text: "Основные задачи" });
  addBulletText(ctx, slide, {
    x: 530,
    y: 238,
    w: 650,
    h: 280,
    lines: [
      "проанализировать предметную область и требования к автоматизации;",
      "спроектировать структуру данных и не менее восьми взаимосвязанных таблиц;",
      "реализовать регистрацию, просмотр, редактирование и поиск заявок;",
      "обеспечить хранение истории статусов и комментариев менеджеров;",
      "сформировать отчеты по выбранному периоду с экспортом результатов;",
    ],
    fontSize: 23,
  });

  return slide;
}

