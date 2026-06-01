import { addBaseSlide, addBulletText, addPanel, addPanelTitle, addStatCard, facts, palette } from "./common.mjs";

export async function slide05(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Модель данных",
    source: "Источник: схема базы данных CRM Lite и фактическое наполнение SQLite.",
  });

  addPanel(ctx, slide, { x: 48, y: 156, w: 686, h: 430 });
  addPanelTitle(ctx, slide, { x: 76, y: 180, w: 626, text: "ER-диаграмма предметной области" });
  addPanel(ctx, slide, { x: 92, y: 226, w: 160, h: 86, fill: palette.soft, lineFill: palette.accent });
  addPanel(ctx, slide, { x: 286, y: 226, w: 206, h: 104, fill: palette.card, lineFill: palette.accent });
  addPanel(ctx, slide, { x: 526, y: 226, w: 176, h: 122, fill: palette.soft, lineFill: palette.accent });
  addPanel(ctx, slide, { x: 180, y: 388, w: 180, h: 112, fill: palette.card, lineFill: palette.line });
  addPanel(ctx, slide, { x: 394, y: 388, w: 180, h: 112, fill: palette.card, lineFill: palette.line });

  ctx.addText(slide, {
    x: 110,
    y: 242,
    w: 124,
    h: 24,
    text: "clients",
    fontSize: 22,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 110,
    y: 272,
    w: 124,
    h: 30,
    text: "id, full_name,\nphone, email",
    fontSize: 15,
    color: palette.muted,
    align: "center",
  });

  ctx.addText(slide, {
    x: 308,
    y: 242,
    w: 162,
    h: 24,
    text: "requests",
    fontSize: 24,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 308,
    y: 272,
    w: 162,
    h: 42,
    text: "request_number, subject,\nstatus_id, manager_id,\nchannel_id",
    fontSize: 15,
    color: palette.muted,
    align: "center",
  });

  ctx.addText(slide, {
    x: 546,
    y: 240,
    w: 136,
    h: 24,
    text: "dictionaries",
    fontSize: 22,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 546,
    y: 270,
    w: 136,
    h: 54,
    text: "managers\nservices\npriorities\nstatuses\nchannels",
    fontSize: 15,
    color: palette.muted,
    align: "center",
  });

  ctx.addText(slide, {
    x: 192,
    y: 404,
    w: 156,
    h: 22,
    text: "request_comments",
    fontSize: 16,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 198,
    y: 434,
    w: 144,
    h: 34,
    text: "request_id,\nmanager_id, comment",
    fontSize: 14,
    color: palette.muted,
    align: "center",
  });

  ctx.addText(slide, {
    x: 408,
    y: 404,
    w: 152,
    h: 22,
    text: "request_history",
    fontSize: 16,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 410,
    y: 434,
    w: 148,
    h: 34,
    text: "request_id,\nstatus_id, changed_at",
    fontSize: 14,
    color: palette.muted,
    align: "center",
  });

  ctx.addText(slide, {
    x: 250,
    y: 250,
    w: 34,
    h: 18,
    text: "1:N",
    fontSize: 16,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 490,
    y: 250,
    w: 34,
    h: 18,
    text: "N:1",
    fontSize: 16,
    color: palette.accent,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 246,
    y: 330,
    w: 288,
    h: 20,
    text: "clients -> requests <- справочники",
    fontSize: 16,
    color: palette.text,
    bold: true,
    align: "center",
  });
  ctx.addText(slide, {
    x: 236,
    y: 360,
    w: 308,
    h: 20,
    text: "requests -> comments and requests -> history",
    fontSize: 16,
    color: palette.text,
    align: "center",
  });

  addStatCard(ctx, slide, { x: 764, y: 170, w: 140, h: 96, value: facts.tables, label: "таблиц в БД" });
  addStatCard(ctx, slide, { x: 920, y: 170, w: 140, h: 96, value: facts.statuses, label: "статуса обработки" });
  addStatCard(ctx, slide, { x: 1076, y: 170, w: 140, h: 96, value: facts.clients, label: "клиентов в демо-данных" });
  addStatCard(ctx, slide, { x: 764, y: 282, w: 140, h: 96, value: facts.requests, label: "заявки для демонстрации" });
  addStatCard(ctx, slide, { x: 920, y: 282, w: 140, h: 96, value: facts.comments, label: "комментария менеджеров" });
  addStatCard(ctx, slide, { x: 1076, y: 282, w: 140, h: 96, value: facts.history, label: "записей истории" });

  addPanel(ctx, slide, { x: 764, y: 402, w: 452, h: 184 });
  addPanelTitle(ctx, slide, { x: 792, y: 426, w: 392, text: "Ключевые сущности и статусы" });
  addBulletText(ctx, slide, {
    x: 792,
    y: 468,
    w: 392,
    h: 96,
    lines: [
      "основные таблицы: clients, requests, request_comments, request_history;",
      "справочники: managers, services, priorities, contact_channels;",
      `статусы: ${facts.statusList.join(", ")}.`,
    ],
    fontSize: 18,
  });

  return slide;
}
