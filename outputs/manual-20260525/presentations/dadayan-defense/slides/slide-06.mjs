import { addBaseSlide, addBulletText, addPanel, addPanelTitle, paths } from "./common.mjs";

export async function slide06(presentation, ctx) {
  const slide = addBaseSlide(presentation, ctx, {
    title: "Основной интерфейс приложения",
    source: "Источник: реальные скриншоты главного окна и формы регистрации заявки.",
  });

  addPanel(ctx, slide, { x: 48, y: 160, w: 582, h: 338 });
  addPanelTitle(ctx, slide, { x: 74, y: 184, w: 520, text: "Главное окно" });
  await ctx.addImage(slide, {
    path: paths.mainWindow,
    x: 74,
    y: 220,
    w: 530,
    h: 250,
    fit: "contain",
    alt: "Главное окно CRM Lite",
  });

  addPanel(ctx, slide, { x: 650, y: 160, w: 582, h: 338 });
  addPanelTitle(ctx, slide, { x: 676, y: 184, w: 520, text: "Форма создания и редактирования" });
  await ctx.addImage(slide, {
    path: paths.requestForm,
    x: 676,
    y: 220,
    w: 530,
    h: 250,
    fit: "contain",
    alt: "Форма заявки",
  });

  addPanel(ctx, slide, { x: 48, y: 520, w: 582, h: 92 });
  addBulletText(ctx, slide, {
    x: 74,
    y: 542,
    w: 530,
    h: 50,
    lines: [
      "таблица заявок, фильтрация по статусу и быстрый поиск по клиенту;",
      "переход к карточке обращения и базовым CRUD-операциям;",
    ],
    fontSize: 18,
  });

  addPanel(ctx, slide, { x: 650, y: 520, w: 582, h: 92 });
  addBulletText(ctx, slide, {
    x: 676,
    y: 542,
    w: 530,
    h: 50,
    lines: [
      "выбор услуги, приоритета, канала и ответственного менеджера;",
      "внесение описания, комментариев и контроль статуса обработки;",
    ],
    fontSize: 18,
  });

  return slide;
}

