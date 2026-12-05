(() => {
  'use strict';
  const get = id => document.getElementById(id);
  const menu = document.querySelector('.menu');
  const nav = get('nav');
  if (menu && nav) {
    const showMenu = open => {
      menu.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    };
    menu.addEventListener('click', () => showMenu(menu.getAttribute('aria-expanded') === 'false'));
    nav.addEventListener('click', () => showMenu(false));
    document.addEventListener('click', e => { if (!e.target.closest('.top')) showMenu(false); });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && nav.classList.contains('open')) { showMenu(false); menu.focus(); }
    });
  }

  function minimumDate(eventOrder, today = new Date()) {
    const parts = new Intl.DateTimeFormat('en-GB', {timeZone:'Europe/Budapest', year:'numeric', month:'numeric', day:'numeric'}).formatToParts(today);
    const values = Object.fromEntries(parts.map(({type, value}) => [type, value]));
    const year = Number(values.year), month = Number(values.month), day = Number(values.day);
    const minimum = eventOrder
      ? new Date(Date.UTC(year, month, Math.min(day, new Date(Date.UTC(year, month + 1, 0)).getUTCDate())))
      : new Date(Date.UTC(year, month - 1, day + 7));
    return minimum.toISOString().slice(0, 10);
  }

  function validateItems(items, boxSize = null) {
    if (!items.length || items.some(item => !item.id || !item.name.trim() || !Number.isSafeInteger(item.quantity) || item.quantity < 1)) {
      return 'Válassz süteményt, és minden tételnél pozitív, egész darabszámot adj meg.';
    }
    const varieties = new Map();
    for (const item of items) {
      const key = item.id === 'custom' ? 'custom:' + item.name.trim().toLocaleLowerCase('hu') : item.id;
      varieties.set(key, (varieties.get(key) || 0) + item.quantity);
    }
    if (boxSize !== null) {
      if (![12, 24, 36].includes(boxSize)) return 'Válassz 12, 24 vagy 36 darabos sütiboxot.';
      if (varieties.size < 2) return 'A sütiboxba legalább kétféle süteményt válassz.';
      if ([...varieties.values()].some(quantity => quantity < 6)) return 'A sütiboxban minden választott fajtából legalább 6 darab legyen.';
      if ([...varieties.values()].reduce((a, b) => a + b, 0) !== boxSize) return `Pontosan ${boxSize} darab süteményt állíts össze a kiválasztott boxhoz.`;
    }
    return '';
  }

  const form = get('order-form');
  if (!form) return;
  const data = window.ROZSAKREM_DATA;
  if (!data?.products) return;
  const products = data.products;
  const params = new URLSearchParams(location.search);
  const suppliedOccasion = params.get('alkalom');
  const occasions = ['birthday', 'visit', 'wedding', 'event', 'just-because'];
  const kinds = ['sutemeny', 'torta', 'rendezveny', 'box'];
  let kind = kinds.includes(params.get('tipus')) ? params.get('tipus') : 'sutemeny';
  if (occasions.includes(suppliedOccasion)) kind = ['wedding', 'event'].includes(suppliedOccasion) ? 'rendezveny' : 'box';
  const category = ['edes', 'sos', 'torta', 'eskuvo', 'unnepi'].includes(params.get('kategoria')) ? params.get('kategoria') : 'osszes';
  const isCake = kind === 'torta';
  const isBox = kind === 'box';
  const isEventKind = kind === 'rendezveny';
  const titles = {sutemeny:'Süteményt szeretnék rendelni', torta:'Tortát szeretnék rendelni', rendezveny:'Desszerteket szeretnék a rendezvényemre', box:'Sütiboxot szeretnék rendelni'};
  get('order-title').textContent = titles[kind];
  document.title = titles[kind] + ' | Vaj & Morzsa';
  if (isCake) get('order-intro').textContent = 'Mondd el, hány tortát és hány szelettel szeretnél, milyen ízekkel és díszítéssel. A részleteket veled egyeztetem.';
  if (isBox) get('order-intro').textContent = 'Állíts össze 12, 24 vagy 36 darabos sütiboxot. Válassz legalább kétfélét, fajtánként legalább 6 darabbal. A boxba kerülő pontos választékot veled egyeztetem.';
  if (isEventKind) get('order-intro').textContent = 'Válaszd ki a desszerteket, és írd meg az időpontot, a helyszínt és a vendégek számát. Az alkalom előtt legalább egy hónappal jelezd az igényedet.';
  get('box-options').hidden = !isBox;
  get('box-size').disabled = !isBox;
  get('cake-slices-field').hidden = !isCake;
  get('cake-slices').disabled = !isCake;
  get('cake-slices').required = isCake;
  get('add-item').textContent = isCake ? 'Másik tortát is kérek' : 'Másik süteményt is kérek';
  if (occasions.includes(suppliedOccasion)) get('order-occasion').value = suppliedOccasion;
  else if (isEventKind || category === 'eskuvo') get('order-occasion').value = 'wedding';

  const candidates = products.filter(p => {
    if (isCake) return p.categories.includes('torta');
    if (isBox) return !p.categories.includes('torta');
    if (category !== 'osszes') return p.categories.includes(category) && !p.categories.includes('torta');
    return !p.categories.includes('torta');
  });
  let sequence = 0;
  const rows = get('product-rows');
  const result = get('order-summary');
  const error = get('form-error');
  const byId = new Map(products.map(p => [p.id, p]));
  const productImage = product => category === 'eskuvo' ? product.originalImage || product.image : product.image;
  const eventOrder = () => isEventKind || ['wedding', 'event'].includes(get('order-occasion').value);

  function refreshDates() {
    const event = eventOrder();
    get('date-label').textContent = event ? 'Tervezett dátum (legalább egy hónap múlva)' : 'Tervezett dátum (legalább 7 nap múlva)';
    get('order-date').min = minimumDate(event);
    for (const [fieldId, inputId] of [['guest-field', 'order-guests'], ['venue-field', 'order-venue']]) {
      get(fieldId).hidden = !event;
      get(inputId).disabled = !event;
      get(inputId).required = event;
    }
    get('serving-field').hidden = !event;
    get('order-serving').disabled = !event;
  }

  function readItems() {
    return [...rows.children].map(row => {
      const id = row.querySelector('select').value;
      return {id, name:id === 'custom' ? row.querySelector('.custom-name').value.trim() : byId.get(id)?.name || '', quantity:Number(row.querySelector('.item-quantity').value)};
    });
  }

  function refreshBox() {
    [...rows.children].forEach(row => { row.querySelector('.remove-item').disabled = rows.children.length === 1; });
    if (!isBox) return;
    const count = readItems().reduce((sum, item) => sum + (Number.isFinite(item.quantity) ? item.quantity : 0), 0);
    const size = Number(get('box-size').value);
    get('box-status').textContent = count === size ? `${count} / ${size} darab. Ellenőrizd, hogy legalább két fajtát választottál, fajtánként legalább 6 darabbal.` : count < size ? `${count} / ${size} darab. Még ${size - count} darabnak van hely.` : `${count} / ${size} darab. ${count - size} darabbal több van a boxban.`;
  }

  function clearResult() {
    result.hidden = true;
    error.hidden = true;
    get('customer-email').setCustomValidity('');
  }

  function addRow(productId = '') {
    sequence += 1;
    const row = document.createElement('div');
    row.className = 'order-row';
    const photo = document.createElement('img');
    photo.alt = '';
    photo.src = candidates[0] ? productImage(candidates[0]) : 'images/kinalat/holabda.jpg';
    const label = document.createElement('label');
    label.append(document.createTextNode(isCake ? 'Milyen tortát?' : 'Milyen süteményt?'));
    const select = document.createElement('select');
    select.id = 'item-' + sequence;
    select.name = 'product-' + sequence;
    select.required = true;
    select.add(new Option('Válassz a kínálatból…', ''));
    candidates.forEach(p => select.add(new Option(p.name, p.id)));
    select.add(new Option('Más elképzelésem van', 'custom'));
    label.append(select);
    const quantityLabel = document.createElement('label');
    quantityLabel.className = 'quantity-field';
    quantityLabel.append(document.createTextNode('Hány db?'));
    const quantity = document.createElement('input');
    quantity.className = 'item-quantity';
    quantity.type = 'number'; quantity.min = '1'; quantity.step = '1'; quantity.inputMode = 'numeric'; quantity.required = true;
    quantity.name = 'quantity-' + sequence;
    quantity.value = isBox ? '6' : '1';
    quantityLabel.append(quantity);
    const remove = document.createElement('button');
    remove.type = 'button'; remove.className = 'remove-item'; remove.textContent = '×';
    remove.setAttribute('aria-label', 'Tétel eltávolítása');
    remove.addEventListener('click', () => { row.remove(); clearResult(); refreshBox(); get('add-item').focus(); });
    const customLabel = document.createElement('label');
    customLabel.className = 'custom-item'; customLabel.hidden = true;
    customLabel.append(document.createTextNode('Milyen finomságot szeretnél?'));
    const custom = document.createElement('input');
    custom.className = 'custom-name'; custom.name = 'custom-' + sequence;
    custom.disabled = true; custom.maxLength = 150;
    customLabel.append(custom);
    select.addEventListener('change', () => {
      const product = byId.get(select.value);
      if (product) photo.src = productImage(product);
      customLabel.hidden = select.value !== 'custom';
      custom.disabled = select.value !== 'custom';
      custom.required = select.value === 'custom';
      clearResult(); refreshBox();
    });
    row.append(photo, label, quantityLabel, remove, customLabel);
    rows.append(row);
    if (candidates.some(p => p.id === productId)) { select.value = productId; photo.src = productImage(byId.get(productId)); }
    refreshBox();
    return select;
  }

  addRow(params.get('termek'));
  if (isBox) addRow();
  get('add-item').addEventListener('click', () => { clearResult(); addRow().focus(); });
  get('box-size').addEventListener('change', refreshBox);
  get('order-occasion').addEventListener('change', refreshDates);
  form.addEventListener('input', () => { clearResult(); refreshBox(); });
  form.addEventListener('change', clearResult);
  refreshDates();

  function summaryParagraph(text) {
    const p = document.createElement('p'); p.textContent = text; return p;
  }

  form.addEventListener('submit', e => {
    e.preventDefault();
    clearResult();
    refreshDates();
    if (!get('customer-email').value.trim() && !get('customer-phone').value.trim()) {
      get('customer-email').setCustomValidity('Add meg az e-mail-címedet vagy a telefonszámodat.');
    }
    if (!form.reportValidity()) {
      error.textContent = 'Nézd át a megjelölt mezőket.';
      error.hidden = false;
      return;
    }
    const items = readItems();
    const issue = validateItems(items, isBox ? Number(get('box-size').value) : null);
    if (issue) { error.textContent = issue; error.hidden = false; error.scrollIntoView({block:'center'}); return; }
    const content = get('summary-content');
    content.replaceChildren();
    const list = document.createElement('ul');
    items.forEach(item => { const li = document.createElement('li'); li.textContent = `${item.name}: ${item.quantity} db` + (isCake ? `, tortánként ${get('cake-slices').value} szelet` : ''); list.append(li); });
    content.append(list);
    if (isBox) content.append(summaryParagraph(`${get('box-size').value} darabos sütibox.`));
    const date = new Intl.DateTimeFormat('hu-HU', {timeZone:'UTC',year:'numeric',month:'long',day:'numeric'}).format(new Date(get('order-date').value + 'T12:00:00Z'));
    content.append(summaryParagraph(`Alkalom: ${get('order-occasion').selectedOptions[0].text}. Dátum: ${date} Átvétel: ${get('order-place').value}.`));
    if (eventOrder()) content.append(summaryParagraph(`${get('order-guests').value} vendég. Helyszín: ${get('order-venue').value.trim()}.`));
    if (eventOrder() && get('order-serving').checked) content.append(summaryParagraph('Kínálókat és dekorációs elemeket is szeretnél. A kiegészítőket az esemény után vissza kell adnod.'));
    if (get('order-details').value.trim()) content.append(summaryParagraph(get('order-details').value.trim()));
    content.append(summaryParagraph(`Elérhetőséged: ${get('customer-name').value.trim()} — ${[get('customer-email').value.trim(), get('customer-phone').value.trim()].filter(Boolean).join(', ')}`));
    result.hidden = false;
    result.focus();
  });
})();
