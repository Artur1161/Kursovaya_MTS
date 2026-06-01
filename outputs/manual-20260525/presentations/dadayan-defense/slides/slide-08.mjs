import { addBaseSlide, addBulletText, addPanel, addPanelTitle, palette } from "./common.mjs";

export async function slide08(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Выводы",
    source: "Источник: итоги разработки, документации и восстановления полного комплекта проекта.",
  });

  addPanel(ctx, slide, { x: 48, y: 164, w: 690, h: 408 });
  addPanelTitle(ctx, slide, { x: 76, y: 192, w: 620, text: "Результаты проекта" });
  addBulletText(ctx, slide, {
    x: 76,
    y: 236,
    w: 620,
    h: 260,
    lines: [
      "разработано настольное приложение CRM Lite для учета и сопровождения клиентских заявок;",
      "спроектирована и реализована база данных SQLite с девятью взаимосвязанными таблицами;",
      "подготовлены диаграммы, документация, скриншоты интерфейса и пояснительная записка;",
      "реализованы отчеты по периоду и статусам, а также средства демонстрации работы системы;",
      "восстановлен полный комплект материалов для защиты: код, БД, диаграммы и итоговые документы;",
    ],
    fontSize: 21,
  });

  addPanel(ctx, slide, { x: 776, y: 164, w: 456, h: 188, fill: palette.soft, lineFill: palette.soft });
  addPanelTitle(ctx, slide, { x: 804, y: 194, w: 396, text: "Практическая ценность" });
  ctx.addText(slide, {
    x: 804,
    y: 236,
    w: 396,
    h: 86,
    text: "Система может использоваться как учебный прототип для демонстрации автоматизации обработки обращений в отделе продаж.",
    fontSize: 21,
    color: palette.text,
    bold: true,
  });

  addPanel(ctx, slide, { x: 776, y: 384, w: 456, h: 188 });
  addPanelTitle(ctx, slide, { x: 804, y: 414, w: 396, text: "Дальнейшее развитие" });
  addBulletText(ctx, slide, {
    x: 804,
    y: 456,
    w: 396,
    h: 90,
    lines: [
      "авторизация пользователей и разграничение ролей;",
      "расширенная аналитика по эффективности менеджеров;",
      "интеграция с внешними каналами приема обращений;",
    ],
    fontSize: 18,
  });

  return slide;
}
