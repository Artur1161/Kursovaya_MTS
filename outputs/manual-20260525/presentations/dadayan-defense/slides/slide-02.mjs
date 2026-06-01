import { addBaseSlide, addBulletText, addPanel, addPanelTitle, palette } from "./common.mjs";

export async function slide02(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Актуальность темы",
    source: "Источник: постановка задачи, план курсовой работы и пояснительная записка.",
  });

  addPanel(ctx, slide, { x: 48, y: 156, w: 1184, h: 80, fill: palette.soft, lineFill: palette.soft });
  ctx.addText(slide, {
    x: 74,
    y: 178,
    w: 1132,
    h: 38,
    text: "Учет обращений в таблицах и переписке усложняет контроль, тормозит обработку заявок и не дает целостной истории работы с клиентом.",
    fontSize: 24,
    color: palette.text,
    bold: true,
  });

  addPanel(ctx, slide, { x: 48, y: 264, w: 560, h: 330 });
  addPanelTitle(ctx, slide, { x: 76, y: 288, w: 500, text: "Проблемы ручного учета" });
  addBulletText(ctx, slide, {
    x: 76,
    y: 330,
    w: 500,
    h: 230,
    lines: [
      "данные о клиентах и заявках разрознены по разным файлам и каналам связи;",
      "сложно быстро найти нужное обращение и проверить его актуальный статус;",
      "нет единой истории комментариев и смены этапов обработки;",
      "подготовка отчетов требует ручной сверки и повторного ввода данных;",
    ],
    fontSize: 22,
  });

  addPanel(ctx, slide, { x: 640, y: 264, w: 592, h: 330 });
  addPanelTitle(ctx, slide, { x: 668, y: 288, w: 530, text: "Операционные последствия" });
  addBulletText(ctx, slide, {
    x: 668,
    y: 330,
    w: 530,
    h: 230,
    lines: [
      "увеличивается время регистрации и сопровождения обращения;",
      "руководителю сложнее контролировать загрузку менеджеров и сроки реакции;",
      "возрастает риск потери заявки или некорректного ответа клиенту;",
      "аналитика по периоду и статусам становится запоздалой и неточной;",
    ],
    fontSize: 22,
  });

  return slide;
}

