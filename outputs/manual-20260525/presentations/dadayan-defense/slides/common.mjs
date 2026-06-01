export const palette = {
  paper: "#f5f2ea",
  card: "#ffffff",
  text: "#141414",
  muted: "#5b5852",
  accent: "#d52b1e",
  line: "#d8d0c2",
  soft: "#efe8dc",
};

export const project = {
  title: "Автоматизация учета и обработки заявок клиентов в отделе продаж ПАО «МТС»",
  student: "Дадаян Артур Левонович",
  supervisor: "Рыбаков Александр Сергеевич",
  group: "ИПО-21.24",
  year: "2026",
  technologies: ["Python", "Tkinter", "SQLite"],
  topicLine: "Курсовой проект по разработке настольной информационной системы",
};

export const facts = {
  tables: 9,
  statuses: 4,
  clients: 5,
  requests: 4,
  comments: 4,
  history: 5,
  managers: 8,
  services: 4,
  priorities: 4,
  channels: 4,
  statusList: ["Новая", "В работе", "Ожидает клиента", "Закрыта"],
};

export const paths = {
  architecture: "C:/Users/vadim/Desktop/###/output/diagrams/architecture.png",
  erd: "C:/Users/vadim/Desktop/###/output/diagrams/erd.png",
  mainWindow: "C:/Users/vadim/Desktop/###/output/screenshots/main_window.png",
  requestForm: "C:/Users/vadim/Desktop/###/output/screenshots/request_form.png",
  reportsWindow: "C:/Users/vadim/Desktop/###/output/screenshots/reports_window.png",
};

export function addBaseSlide(presentation, ctx, options) {
  const { title, kicker = "Защита курсового проекта", source } = options;
  const slide = presentation.slides.add();
  slide.background.fill = palette.paper;

  ctx.addText(slide, {
    x: 48,
    y: 26,
    w: 330,
    h: 20,
    text: kicker,
    fontSize: 13,
    color: palette.accent,
    bold: true,
  });

  ctx.addText(slide, {
    x: 48,
    y: 52,
    w: 930,
    h: 68,
    text: title,
    fontSize: 40,
    color: palette.text,
    bold: true,
    face: ctx.fonts.title,
  });

  ctx.addShape(slide, {
    x: 48,
    y: 126,
    w: 120,
    h: 6,
    fill: palette.accent,
    line: ctx.line(palette.accent, 0),
  });

  addFooter(ctx, slide, source);
  return slide;
}

export function addFooter(ctx, slide, source) {
  ctx.addShape(slide, {
    x: 48,
    y: 676,
    w: 1184,
    h: 1,
    fill: palette.line,
    line: ctx.line(palette.line, 0),
  });

  ctx.addText(slide, {
    x: 48,
    y: 683,
    w: 1040,
    h: 18,
    text: source,
    fontSize: 11,
    color: palette.muted,
  });

  ctx.addText(slide, {
    x: 1136,
    y: 683,
    w: 96,
    h: 18,
    text: String(ctx.slideNumber).padStart(2, "0"),
    fontSize: 11,
    color: palette.muted,
    bold: true,
    align: "right",
  });
}

export function addPanel(ctx, slide, options) {
  const {
    x,
    y,
    w,
    h,
    fill = palette.card,
    lineFill = palette.line,
    lineWidth = 1,
  } = options;
  return ctx.addShape(slide, {
    x,
    y,
    w,
    h,
    fill,
    line: ctx.line(lineFill, lineWidth),
  });
}

export function addPanelTitle(ctx, slide, options) {
  const { x, y, w, text } = options;
  ctx.addText(slide, {
    x,
    y,
    w,
    h: 28,
    text,
    fontSize: 20,
    color: palette.text,
    bold: true,
  });
}

export function addBulletText(ctx, slide, options) {
  const { x, y, w, h, lines, fontSize = 22, color = palette.text } = options;
  ctx.addText(slide, {
    x,
    y,
    w,
    h,
    text: lines.map((line) => `• ${line}`).join("\n"),
    fontSize,
    color,
  });
}

export function addStatCard(ctx, slide, options) {
  const { x, y, w, h, value, label } = options;
  addPanel(ctx, slide, { x, y, w, h, fill: palette.card });
  ctx.addText(slide, {
    x: x + 18,
    y: y + 14,
    w: w - 36,
    h: 42,
    text: String(value),
    fontSize: 30,
    color: palette.accent,
    bold: true,
    face: ctx.fonts.title,
  });
  ctx.addText(slide, {
    x: x + 18,
    y: y + 56,
    w: w - 36,
    h: h - 68,
    text: label,
    fontSize: 15,
    color: palette.muted,
  });
}

export function addPill(ctx, slide, options) {
  const { x, y, w, text } = options;
  addPanel(ctx, slide, {
    x,
    y,
    w,
    h: 34,
    fill: palette.card,
    lineFill: palette.line,
  });
  ctx.addText(slide, {
    x,
    y: y + 7,
    w,
    h: 18,
    text,
    fontSize: 14,
    color: palette.text,
    bold: true,
    align: "center",
  });
}

