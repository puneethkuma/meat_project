/* ============ ICON LIBRARY ============ */
const ICONS = {
  drumstick: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M40 8c-6 0-11 4-13 9-4-1-8 1-9 5-3 1-5 4-5 7 0 5 4 9 9 9h1c-1 3-1 6 1 8 2 3 6 4 9 3l2 9h5l-2-10c3-1 5-3 6-6 5-1 9-5 9-10 0-2-1-4-2-5 3-2 5-5 5-9 0-6-5-10-11-10zm-19 20a3 3 0 110-6 3 3 0 010 6z"/></svg>`,
  breast: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M32 8c11 0 20 8 20 20 0 10-7 18-16 20-1 3-4 5-4 5s-3-2-4-5c-9-2-16-10-16-20C12 16 21 8 32 8z"/></svg>`,
  wing: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M10 40c6-14 20-26 40-28-4 8-4 14 0 20-8 2-14 8-16 16-3-1-6-4-7-8-4 2-9 2-13 0-2-1-3-3-4 0z"/></svg>`,
  wholebird: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M22 10c8-4 16-2 20 4 6-2 12 1 13 6-4-1-6 1-6 4 4 2 6 6 4 10-2-3-5-4-8-3 1 4-1 8-5 10 0-3-2-5-4-6-3 6-10 9-17 7-8-2-13-9-12-17 1-6 6-11 15-15z"/></svg>`,
  mince: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M12 36c0-4 4-6 8-5 1-4 6-6 10-4 2-4 8-5 11-2 4-1 9 1 9 6 3 1 4 4 3 7-1 4-6 6-10 5-2 3-7 4-10 2-3 2-8 1-10-2-4 1-8-1-9-5-2-1-2-2-2-2z"/></svg>`,
  curry_chicken: `<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="20" fill="none" stroke="currentColor" stroke-width="3"/><path fill="currentColor" d="M24 24l6 6-6 6 4 4 6-6 6 6 4-4-6-6 6-6-4-4-6 6-6-6z"/></svg>`,
  mutton_curry: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M14 20c0-6 5-11 12-11 5 0 9 3 11 7 2-4 6-7 11-7 7 0 12 5 12 11 0 5-3 9-7 10 1 2 1 5-1 7-2 3-6 4-9 3l-2 11h-6l-1-9c-3 1-6 0-8-2-2-2-3-5-2-8-4-1-8-5-8-10 0-1 0-1 0-2z"/></svg>`,
  chops: `<svg viewBox="0 0 64 64"><circle cx="24" cy="30" r="16" fill="none" stroke="currentColor" stroke-width="4"/><path fill="currentColor" d="M36 26l18-10 4 6-16 12z"/></svg>`,
  liver: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M14 26c4-10 16-16 28-12 8 3 14 11 12 20-2 9-12 15-22 13-9-2-16-9-18-17-1-2-1-3 0-4z"/></svg>`,
  mutton_mince: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M10 34c0-4 4-6 8-5 1-4 6-6 10-4 2-4 8-5 11-2 4-1 9 1 9 6 3 1 4 4 3 7-1 4-6 6-10 5-2 3-7 4-10 2-3 2-8 1-10-2-4 1-8-1-9-5-2-1-2-2-2-2z"/></svg>`,
  prawn: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M50 14c-10-4-22 0-27 10-3 6-2 13 2 18-4 1-8 4-9 8 5 1 10-1 13-4 4 4 10 6 16 4 9-3 15-12 13-21-1-6-4-11-8-15zM20 40c-2 2-3 5-2 8"/></svg>`,
  pomfret: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M6 32c8-10 20-16 32-14-3 5-3 9 0 14-3 5-3 9 0 14-12 2-24-4-32-14zm42-9l10-7-3 9 6 7-9-1-4 8-4-8-9 1 6-7-3-9z"/></svg>`,
  rohu: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M4 32c10-8 24-12 34-9-2 4-2 5 0 9-2 4-2 5 0 9-10 3-24-1-34-9zm38-6c6-4 12-6 16-4-2 2-2 3 0 4-4 2-10 4-16 4-2 0-2-2 0-4z"/></svg>`,
  fillet: `<svg viewBox="0 0 64 64"><rect x="10" y="20" width="44" height="24" rx="8" fill="none" stroke="currentColor" stroke-width="3"/><path d="M18 26q8 6 0 12M30 24q8 8 0 16M42 26q8 6 0 12" stroke="currentColor" stroke-width="2" fill="none"/></svg>`,
  crab: `<svg viewBox="0 0 64 64"><ellipse cx="32" cy="30" rx="18" ry="12" fill="currentColor"/><path fill="none" stroke="currentColor" stroke-width="3" d="M14 26L4 18M14 34L4 40M50 26l10-8M50 34l10 6M22 18l-4-8M42 18l4-8"/></svg>`,
  surmai: `<svg viewBox="0 0 64 64"><path fill="currentColor" d="M4 34c10-10 26-16 38-12-3 5-3 9 0 12-3 5-3 9 0 12-12 4-28-2-38-12zm44-8l10-6-2 8 6 6-8 0-4 8-4-8-8 0 6-6z"/></svg>`,
};

/* ============ PRODUCT DATA ============ */
// Every product carries full PDP content (desc, highlights, nutrition,
// shelf life, serving size) so the detail modal never has to guess —
// same shape a real catalogue API would return per product.
const PRODUCTS = [
  // Chicken
  {id:'c1',cat:'chicken',name:'Chicken Curry Cut',meta:'Bone-in · 500g',price:239,was:279,icon:'curry_chicken',tag:'Bestseller',
    desc:"Our signature curry cut — bone-in chicken hand-chopped to the perfect size for slow-cooked curries and gravies. Sourced from farms within 100km and cut fresh every morning.",
    points:["Hand-cut, bone-in pieces for maximum flavour in gravies","Sourced from antibiotic-free farms, delivered same-day","Air-chilled, never frozen — locks in natural juiciness"],
    nutrition:{cal:215,protein:27,fat:11,carbs:0}, shelfLife:"Best consumed within 24 hrs of delivery. Refrigerate at 0–4°C, or freeze for up to 2 months.", serves:"Serves 2–3"},
  {id:'c2',cat:'chicken',name:'Boneless Chicken Breast',meta:'Skinless · 450g',price:319,was:349,icon:'breast',tag:'High Protein',
    desc:"Lean, skinless breast fillets trimmed of visible fat — ideal for grilling, stir-fries and high-protein meals. Cut fresh to order, never pre-packed.",
    points:["100% boneless — zero prep waste","High-protein, low-fat cut, great for fitness diets","Skinless & trimmed, ready to marinate"],
    nutrition:{cal:165,protein:31,fat:3.6,carbs:0}, shelfLife:"Use within 24 hrs, refrigerated at 0–4°C, or freeze up to 3 months.", serves:"Serves 2"},
  {id:'c3',cat:'chicken',name:'Chicken Drumsticks',meta:'8 pcs · 500g',price:229,was:249,icon:'drumstick',tag:"Kids' Favourite",
    desc:"Juicy, bone-in drumsticks — a family favourite for roasting, frying or slow braising. Evenly sized pieces for consistent cooking.",
    points:["8 evenly-sized drumsticks per pack","Skin-on for extra flavour while roasting or frying","Great for kids' tiffins and party snacks"],
    nutrition:{cal:172,protein:24,fat:8,carbs:0}, shelfLife:"Refrigerate at 0–4°C and use within 24–48 hrs, or freeze up to 3 months.", serves:"Serves 3–4"},
  {id:'c4',cat:'chicken',name:'Chicken Wings',meta:'12 pcs · 450g',price:199,was:219,icon:'wing',tag:'Party Pack',
    desc:"Plump, meaty wings cut for maximum crunch — perfect for your next party platter, air-fryer or tandoor.",
    points:["12 pcs per pack, evenly trimmed","Skin-on for that classic crispy bite","Marinates beautifully — ready in 20 minutes"],
    nutrition:{cal:203,protein:18,fat:14,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 2 months.", serves:"Serves 3–4"},
  {id:'c5',cat:'chicken',name:'Chicken Keema (Mince)',meta:'Ground · 500g',price:259,was:279,icon:'mince',tag:'Fresh Ground',
    desc:"Freshly ground chicken mince, double-minced for a smooth, even texture — perfect for kebabs, keema curry and stuffed parathas.",
    points:["Freshly minced in-house, never pre-packed frozen mince","Great source of lean protein","Versatile — kebabs, keema, momos & more"],
    nutrition:{cal:143,protein:25,fat:4.3,carbs:0}, shelfLife:"Best used within 24 hrs. Refrigerate at 0–4°C, or freeze up to 2 months.", serves:"Serves 2–3"},
  {id:'c6',cat:'chicken',name:'Whole Chicken, Skinless',meta:'Cleaned · 1kg',price:279,was:309,icon:'wholebird',tag:'Family Pack',
    desc:"A whole, skinless bird cleaned and dressed in-house — great for roasting, biryani or a hearty Sunday curry.",
    points:["Whole bird, evenly dressed and cleaned","Skinless for a lighter, leaner meal","Great value for family-sized meals"],
    nutrition:{cal:150,protein:27,fat:4,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 3 months.", serves:"Serves 4–5"},
  {id:'c7',cat:'chicken',name:'Chicken Lollipop',meta:'10 pcs · 400g',price:249,was:269,icon:'drumstick',tag:'Ready To Fry',
    desc:"Frenched drumettes, shaped and trimmed to the classic 'lollipop' — ready to marinate and fry for your favourite starter.",
    points:["10 pcs, shaped & frenched for easy handling","Ready-to-fry — minimal prep needed","A party favourite, kid-approved"],
    nutrition:{cal:190,protein:20,fat:11,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24 hrs, or freeze up to 2 months.", serves:"Serves 2–3"},
  {id:'c8',cat:'chicken',name:'Boneless Chicken Cubes',meta:'Curry-ready · 500g',price:329,was:359,icon:'breast',tag:'Trending',
    desc:"Evenly diced boneless cubes, cut for quick, uniform cooking — ideal for curries, kebabs and stir-fries.",
    points:["Uniformly cubed for even cooking","100% boneless, no trimming needed","Cooks in half the time of bone-in cuts"],
    nutrition:{cal:165,protein:29,fat:4.5,carbs:0}, shelfLife:"Use within 24 hrs, refrigerated at 0–4°C, or freeze up to 3 months.", serves:"Serves 2–3"},

  // Mutton
  {id:'m1',cat:'mutton',name:'Mutton Curry Cut',meta:'Bone-in · 500g',price:549,was:599,icon:'mutton_curry',tag:'Bestseller',
    desc:"Traditional bone-in curry cut goat meat, hand-chopped for rich, slow-cooked gravies. Sourced fresh from trusted local farms.",
    points:["Bone-in pieces for deep, rich curry flavour","Farm-fresh goat meat, hand-trimmed","Perfect for dhaba-style slow-cooked curries"],
    nutrition:{cal:258,protein:25,fat:17,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 2 months.", serves:"Serves 2–3"},
  {id:'m2',cat:'mutton',name:'Boneless Mutton Cubes',meta:'Curry-ready · 500g',price:629,was:669,icon:'mutton_curry',tag:'Premium',
    desc:"Tender, boneless cubes trimmed of excess fat — cut for quicker cooking without compromising on flavour.",
    points:["100% boneless, evenly cubed","Trimmed of excess fat for a leaner cut","Cooks faster than bone-in cuts"],
    nutrition:{cal:220,protein:27,fat:12,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 2 months.", serves:"Serves 2–3"},
  {id:'m3',cat:'mutton',name:'Mutton Chops',meta:'8 pcs · 500g',price:589,was:629,icon:'chops',tag:'Grill Special',
    desc:"Thick-cut rib chops, perfect for grilling, pan-searing or slow braising into a hearty curry.",
    points:["8 thick-cut chops per pack","Ideal for grilling or pan-searing","Rich marbling for extra flavour"],
    nutrition:{cal:270,protein:24,fat:19,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 2 months.", serves:"Serves 3–4"},
  {id:'m4',cat:'mutton',name:'Mutton Liver',meta:'Cleaned · 400g',price:329,was:359,icon:'liver',tag:'Iron Rich',
    desc:"Cleaned and trimmed goat liver — an iron-rich delicacy, ready to cook into a spicy fry or masala.",
    points:["Thoroughly cleaned and trimmed","Rich source of iron and vitamin A","Cooks quickly — ready in under 15 minutes"],
    nutrition:{cal:165,protein:26,fat:5,carbs:4}, shelfLife:"Best used within 24 hrs. Refrigerate at 0–4°C.", serves:"Serves 2"},
  {id:'m5',cat:'mutton',name:'Mutton Keema (Mince)',meta:'Ground · 500g',price:569,was:609,icon:'mutton_mince',tag:'Fresh Ground',
    desc:"Freshly minced goat meat, double-ground for a smooth texture — perfect for keema curry, kebabs or samosa filling.",
    points:["Freshly minced in-house daily","Smooth, even texture for kebabs & keema","No added fat or fillers"],
    nutrition:{cal:234,protein:24,fat:15,carbs:0}, shelfLife:"Best used within 24 hrs. Refrigerate at 0–4°C, or freeze up to 2 months.", serves:"Serves 2–3"},
  {id:'m6',cat:'mutton',name:'Mutton Ribs',meta:'Bone-in · 500g',price:559,was:599,icon:'chops',tag:'Slow Cook',
    desc:"Meaty rib pieces, bone-in — ideal for slow braising, smoking or a rich, low-and-slow curry.",
    points:["Bone-in ribs for deep, slow-cooked flavour","Great for braising and smoking","Generous meat-to-bone ratio"],
    nutrition:{cal:265,protein:23,fat:20,carbs:0}, shelfLife:"Refrigerate at 0–4°C, use within 24–48 hrs, or freeze up to 2 months.", serves:"Serves 2–3"},

  // Seafood
  {id:'s1',cat:'seafood',name:'Tiger Prawns',meta:'Deveined · 400g',price:449,was:499,icon:'prawn',tag:'Bestseller',
    desc:"Plump tiger prawns, deveined and cleaned — ready for a quick stir-fry, curry or grill.",
    points:["Deveined & cleaned, ready to cook","Firm texture, naturally sweet flavour","Cooks in under 5 minutes"],
    nutrition:{cal:99,protein:24,fat:0.3,carbs:0.2}, shelfLife:"Best used within 24 hrs. Keep refrigerated at 0–4°C, or freeze up to 1 month.", serves:"Serves 2"},
  {id:'s2',cat:'seafood',name:'Pomfret, Whole Cleaned',meta:'2 pcs · 500g',price:479,was:519,icon:'pomfret',tag:'Coastal Pick',
    desc:"Whole pomfret, scaled and cleaned in-house — a coastal classic for frying, steaming or a Goan-style curry.",
    points:["2 whole pomfrets, scaled & gutted","Firm white flesh, mild flavour","Great for pan-frying or steaming whole"],
    nutrition:{cal:130,protein:20,fat:5,carbs:0}, shelfLife:"Best used within 24 hrs. Keep refrigerated at 0–4°C.", serves:"Serves 2"},
  {id:'s3',cat:'seafood',name:'Rohu Curry Cut',meta:'Bone-in · 600g',price:229,was:259,icon:'rohu',tag:'Everyday Value',
    desc:"Classic river fish, cut into curry-ready steaks — an everyday favourite for a light, home-style fish curry.",
    points:["Cut into even, curry-ready steaks","Everyday value pick for daily meals","Mild flavour, pairs well with any masala"],
    nutrition:{cal:97,protein:17,fat:2,carbs:0}, shelfLife:"Best used within 24 hrs. Keep refrigerated at 0–4°C.", serves:"Serves 3"},
  {id:'s4',cat:'seafood',name:'Basa Fish Fillet',meta:'Boneless · 450g',price:339,was:369,icon:'fillet',tag:'Boneless',
    desc:"Boneless, skinless basa fillets — soft and mild-tasting, perfect for pan-frying, curries or fish fingers.",
    points:["100% boneless, skinless fillets","Mild flavour, kid-friendly","Great for fish fry, curry or fingers"],
    nutrition:{cal:90,protein:15,fat:3,carbs:0}, shelfLife:"Best used within 24 hrs. Keep refrigerated at 0–4°C, or freeze up to 2 months.", serves:"Serves 2"},
  {id:'s5',cat:'seafood',name:'Mud Crab',meta:'Live-cleaned · 500g',price:519,was:559,icon:'crab',tag:'Limited Stock',
    desc:"Live-sourced mud crab, cleaned and ready to cook — a coastal favourite for a spicy crab masala.",
    points:["Live-sourced, cleaned to order","Rich, sweet meat, prized by connoisseurs","Limited stock — sourced daily"],
    nutrition:{cal:97,protein:19,fat:1.5,carbs:0}, shelfLife:"Best used within 24 hrs of delivery. Keep refrigerated.", serves:"Serves 2"},
  {id:'s6',cat:'seafood',name:'Surmai (King Fish) Steaks',meta:'Sliced · 500g',price:599,was:649,icon:'surmai',tag:'Premium',
    desc:"Thick king fish steaks, sliced fresh — a premium coastal cut prized for its firm texture and rich flavour.",
    points:["Thick-cut steaks, ideal for frying or grilling","Firm texture that holds together well","A premium coastal favourite"],
    nutrition:{cal:140,protein:22,fat:5,carbs:0}, shelfLife:"Best used within 24 hrs. Keep refrigerated at 0–4°C, or freeze up to 1 month.", serves:"Serves 2–3"},
];

/* ============ STATE ============ */
let activeCat = 'chicken';
let cart = {}; // id -> qty
try {
  const saved = JSON.parse(localStorage.getItem('meatbox_cart') || '{}');
  if (saved && typeof saved === 'object') cart = saved;
} catch (e) { /* ignore corrupt storage */ }

function persistCart(){
  try { localStorage.setItem('meatbox_cart', JSON.stringify(cart)); } catch(e) { /* storage unavailable */ }
}

const prodGrid = document.getElementById('prodGrid');
const tabbar = document.getElementById('tabbar');

function renderProducts(){
  const items = PRODUCTS.filter(p=>p.cat===activeCat);
  prodGrid.innerHTML = items.map(p=>`
    <div class="prod-card" data-id="${p.id}" tabindex="0" role="button" aria-label="View details for ${p.name}">
      <div class="prod-media">
        <svg class="prod-stamp" viewBox="0 0 100 100"><circle class="stamp-ring-outer" cx="50" cy="50" r="46" stroke-width="3"/><circle class="stamp-ring-dash" cx="50" cy="50" r="38" stroke-width="1.6"/><path id="pt${p.id}" d="M20 55 A 30 30 0 0 1 80 55" fill="none"/><text class="stamp-text-sm" style="font-size:8px;letter-spacing:1px"><textPath href="#pt${p.id}" startOffset="50%" text-anchor="middle">FRESH CUT</textPath></text></svg>
        ${ICONS[p.icon]}
        <span class="prod-view-hint">View Details</span>
      </div>
      <div class="prod-body">
        <span class="prod-tag mono">${p.tag}</span>
        <h3 class="prod-name">${p.name}</h3>
        <span class="prod-meta">${p.meta}</span>
        <div class="prod-foot">
          <span class="prod-price"><span class="was">₹${p.was}</span>₹${p.price}</span>
          <button class="add-btn" data-id="${p.id}">Add</button>
        </div>
      </div>
    </div>
  `).join('');
}
renderProducts();

tabbar.addEventListener('click', e=>{
  const tab = e.target.closest('.tab');
  if(!tab) return;
  tabbar.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
  tab.classList.add('active');
  activeCat = tab.dataset.cat;
  renderProducts();
});

/* ============ CART LOGIC ============ */
const cartCountEl = document.getElementById('cartCount');
const drawerBody = document.getElementById('drawerBody');
const drawerTotal = document.getElementById('drawerTotal');
const toast = document.getElementById('toast');
let toastTimer;

function showToast(msg){
  toast.textContent = msg;
  toast.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(()=>toast.classList.remove('show'), 1800);
}

function addToCart(id){
  cart[id] = (cart[id]||0) + 1;
  persistCart();
  updateCartUI();
  showToast('Added to your box');
}
function removeFromCart(id){
  delete cart[id];
  persistCart();
  updateCartUI();
}

function cartTotal(){
  return Object.entries(cart).reduce((sum,[id,qty])=>{
    const p = PRODUCTS.find(x=>x.id===id);
    return sum + (p ? p.price*qty : 0);
  }, 0);
}

function updateCartUI(){
  const totalQty = Object.values(cart).reduce((a,b)=>a+b,0);
  cartCountEl.textContent = totalQty;

  const entries = Object.entries(cart);
  if(entries.length===0){
    drawerBody.innerHTML = `<div class="empty-cart">Your box is empty.<br>Add something fresh from the shop.</div>`;
    drawerTotal.textContent = '₹0';
    refreshCheckoutButton();
    return;
  }
  let total = 0;
  drawerBody.innerHTML = entries.map(([id,qty])=>{
    const p = PRODUCTS.find(x=>x.id===id);
    total += p.price*qty;
    return `
      <div class="cart-item">
        <div class="ci-icon">${ICONS[p.icon]}</div>
        <div class="ci-info">
          <div class="ci-name">${p.name}</div>
          <div class="ci-meta">Qty ${qty} · ₹${p.price} each</div>
        </div>
        <button class="ci-remove" data-id="${id}">Remove</button>
      </div>
    `;
  }).join('');
  drawerTotal.textContent = '₹'+total;
  refreshCheckoutButton();
}

/* ============ PAYMENT METHOD SELECTION ============ */
const payMethods = document.getElementById('payMethods');
const payExtras = {
  PHONEPE: document.getElementById('payExtraPHONEPE'),
  COD: document.getElementById('payExtraCOD'),
};
const checkoutBtnEl = document.getElementById('checkoutBtn');
const phoneInput = document.getElementById('phoneInput');

if(phoneInput){
  phoneInput.addEventListener('input', function(){
    this.value = this.value.replace(/\D/g, '').slice(0, 10);
  });
}

function getSelectedPaymentMethod(){
  const checked = payMethods.querySelector('input[name=paymentMethod]:checked');
  return checked ? checked.value : null;
}

function selectPaymentMethod(method){
  payMethods.querySelectorAll('.pay-method').forEach(el=>{
    const isSelected = el.dataset.method === method;
    el.classList.toggle('selected', isSelected);
    el.querySelector('input').checked = isSelected;
  });
  Object.entries(payExtras).forEach(([key, el])=>{
    if(el) el.classList.toggle('show', key === method);
  });
  refreshCheckoutButton();
}

payMethods.addEventListener('click', e=>{
  const label = e.target.closest('.pay-method');
  if(!label) return;
  selectPaymentMethod(label.dataset.method);
});

function refreshCheckoutButton(){
  if(Object.keys(cart).length === 0){
    checkoutBtnEl.textContent = 'Checkout';
    return;
  }
  const method = getSelectedPaymentMethod();
  const total = cartTotal();
  if(!method){
    checkoutBtnEl.textContent = 'Select a payment method';
  } else if(method === 'COD'){
    checkoutBtnEl.textContent = `Place Order · ₹${total} on Delivery`;
  } else {
    checkoutBtnEl.textContent = `Pay ₹${total} via PhonePe`;
  }
}

prodGrid.addEventListener('click', e=>{
  const btn = e.target.closest('.add-btn');
  if(btn){
    addToCart(btn.dataset.id);
    btn.textContent = 'Added ✓';
    btn.classList.add('added');
    setTimeout(()=>{btn.textContent='Add';btn.classList.remove('added');}, 1200);
    return;
  }
  const card = e.target.closest('.prod-card');
  if(card) openProductModal(card.dataset.id);
});

prodGrid.addEventListener('keydown', e=>{
  const card = e.target.closest('.prod-card');
  if(!card) return;
  if(e.key === 'Enter' || e.key === ' '){
    e.preventDefault();
    openProductModal(card.dataset.id);
  }
});

drawerBody.addEventListener('click', e=>{
  const btn = e.target.closest('.ci-remove');
  if(!btn) return;
  removeFromCart(btn.dataset.id);
});

/* ============ PRODUCT DETAIL MODAL ============ */
const CATEGORY_LABELS = {chicken:'Chicken', mutton:'Mutton', seafood:'Seafood'};
const pdpOverlay = document.getElementById('pdpOverlay');
const pdpModal = document.getElementById('pdpModal');
const pdpClose = document.getElementById('pdpClose');
const pdpBody = document.getElementById('pdpBody');
let pdpActiveId = null;
let pdpQty = 1;

function discountPct(p){
  if(!p.was || p.was <= p.price) return 0;
  return Math.round(((p.was - p.price) / p.was) * 100);
}

function renderPdpQty(){
  const qtyEl = pdpBody.querySelector('.pdp-qty-value');
  const addBtn = pdpBody.querySelector('.pdp-add-btn');
  if(qtyEl) qtyEl.textContent = pdpQty;
  if(addBtn){
    const p = PRODUCTS.find(x=>x.id===pdpActiveId);
    if(p) addBtn.textContent = `Add ${pdpQty > 1 ? pdpQty + ' packs' : ''} · ₹${p.price * pdpQty}`.replace('  ',' ');
  }
}

function relatedProducts(p){
  return PRODUCTS.filter(x=>x.cat===p.cat && x.id!==p.id).slice(0,4);
}

function renderProductModal(p){
  pdpQty = 1;
  const pct = discountPct(p);
  pdpBody.innerHTML = `
    <div class="pdp-media">
      <svg class="prod-stamp pdp-stamp" viewBox="0 0 100 100"><circle class="stamp-ring-outer" cx="50" cy="50" r="46" stroke-width="3"/><circle class="stamp-ring-dash" cx="50" cy="50" r="38" stroke-width="1.6"/><path id="pdpArc" d="M20 55 A 30 30 0 0 1 80 55" fill="none"/><text class="stamp-text-sm" style="font-size:8px;letter-spacing:1px"><textPath href="#pdpArc" startOffset="50%" text-anchor="middle">FRESH CUT</textPath></text></svg>
      <div class="pdp-media-icon">${ICONS[p.icon]}</div>
      ${pct ? `<span class="pdp-discount-badge">${pct}% OFF</span>` : ''}
    </div>
    <div class="pdp-info">
      <div class="pdp-info-scroll">
        <div class="pdp-eyebrow mono">${CATEGORY_LABELS[p.cat] || p.cat} · <span class="pdp-tag-inline">${p.tag}</span></div>
        <h2 class="pdp-name">${p.name}</h2>
        <div class="pdp-meta">${p.meta} · ${p.serves}</div>

        <div class="pdp-price-row">
          <span class="pdp-price">₹${p.price}</span>
          ${p.was ? `<span class="pdp-was">₹${p.was}</span>` : ''}
          ${pct ? `<span class="pdp-save">Save ${pct}%</span>` : ''}
        </div>

        <p class="pdp-desc">${p.desc}</p>

        <ul class="pdp-highlights">
          ${p.points.map(pt=>`<li><svg viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></svg><span>${pt}</span></li>`).join('')}
        </ul>

        <div class="pdp-section">
          <h4>Nutritional Info <span>(per 100g, approx.)</span></h4>
          <div class="pdp-nutrition">
            <div><b>${p.nutrition.cal}</b><span>Calories</span></div>
            <div><b>${p.nutrition.protein}g</b><span>Protein</span></div>
            <div><b>${p.nutrition.fat}g</b><span>Fat</span></div>
            <div><b>${p.nutrition.carbs}g</b><span>Carbs</span></div>
          </div>
        </div>

        <div class="pdp-section">
          <h4>Storage &amp; Shelf Life</h4>
          <p class="pdp-note">${p.shelfLife}</p>
        </div>

        <div class="pdp-section pdp-related-wrap">
          <h4>You may also like</h4>
          <div class="pdp-related">
            ${relatedProducts(p).map(r=>`
              <button class="pdp-related-card" data-id="${r.id}">
                <span class="pdp-related-icon">${ICONS[r.icon]}</span>
                <span class="pdp-related-name">${r.name}</span>
                <span class="pdp-related-price">₹${r.price}</span>
              </button>
            `).join('')}
          </div>
        </div>
      </div>

      <div class="pdp-foot">
        <div class="pdp-qty">
          <button type="button" class="pdp-qty-btn" data-dir="-1" aria-label="Decrease quantity">−</button>
          <span class="pdp-qty-value">1</span>
          <button type="button" class="pdp-qty-btn" data-dir="1" aria-label="Increase quantity">+</button>
        </div>
        <button type="button" class="btn btn-solid pdp-add-btn">Add · ₹${p.price}</button>
      </div>
    </div>
  `;
  renderPdpQty();
}

function openProductModal(id){
  const p = PRODUCTS.find(x=>x.id===id);
  if(!p) return;
  pdpActiveId = id;
  renderProductModal(p);
  pdpOverlay.classList.add('open');
  pdpModal.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeProductModal(){
  pdpOverlay.classList.remove('open');
  pdpModal.classList.remove('open');
  document.body.style.overflow = '';
}

pdpClose.addEventListener('click', closeProductModal);
pdpOverlay.addEventListener('click', closeProductModal);
document.addEventListener('keydown', e=>{
  if(e.key === 'Escape' && pdpModal.classList.contains('open')) closeProductModal();
});

pdpBody.addEventListener('click', e=>{
  const qtyBtn = e.target.closest('.pdp-qty-btn');
  if(qtyBtn){
    const dir = parseInt(qtyBtn.dataset.dir, 10);
    pdpQty = Math.max(1, Math.min(20, pdpQty + dir));
    renderPdpQty();
    return;
  }
  const addBtn = e.target.closest('.pdp-add-btn');
  if(addBtn){
    const p = PRODUCTS.find(x=>x.id===pdpActiveId);
    if(!p) return;
    cart[p.id] = (cart[p.id] || 0) + pdpQty;
    persistCart();
    updateCartUI();
    showToast(`Added ${pdpQty > 1 ? pdpQty + ' packs of ' : ''}${p.name} to your box`);
    closeProductModal();
    return;
  }
  const relatedCard = e.target.closest('.pdp-related-card');
  if(relatedCard){
    openProductModal(relatedCard.dataset.id);
  }
});

/* ============ DRAWER OPEN/CLOSE ============ */
const overlay = document.getElementById('overlay');
const cartDrawer = document.getElementById('cartDrawer');
document.getElementById('cartBtn').addEventListener('click', ()=>{
  cartDrawer.classList.add('open');
  overlay.classList.add('open');
});
function closeDrawer(){
  cartDrawer.classList.remove('open');
  overlay.classList.remove('open');
}
document.getElementById('drawerClose').addEventListener('click', closeDrawer);
overlay.addEventListener('click', ()=>{closeDrawer(); closeMobileMenu();});

/* ============ PAYMENT PROCESSING + RECEIPT ============ */
const payProcessing = document.getElementById('payProcessing');
const payProcessingText = document.getElementById('payProcessingText');
const drawerReceipt = document.getElementById('drawerReceipt');

function showReceipt(data){
  document.getElementById('receiptOrderId').textContent = '#' + data.order_id;
  document.getElementById('receiptBranch').textContent = data.branch;
  document.getElementById('receiptAmount').textContent = '₹' + data.total_amount;
  document.getElementById('receiptMethod').textContent = data.payment_method;
  document.getElementById('receiptStatus').textContent = data.payment_status;

  const txnRow = document.getElementById('receiptTxnRow');
  if(data.transaction_id){
    document.getElementById('receiptTxn').textContent = data.transaction_id;
    txnRow.style.display = '';
  } else {
    txnRow.style.display = 'none';
  }

  const riderRow = document.getElementById('receiptRiderRow');
  if(data.assigned_to){
    document.getElementById('receiptRider').textContent = data.assigned_to;
    riderRow.style.display = '';
  } else {
    riderRow.style.display = 'none';
  }

  const paid = data.payment_status === 'Paid';
  document.getElementById('receiptTitle').textContent = paid ? 'Payment successful!' : 'Order placed!';
  document.getElementById('receiptSub').textContent = paid
    ? 'Your payment was confirmed — your box is on its way.'
    : 'Keep cash ready — your box is on its way.';

  drawerReceipt.classList.add('show');
}

function resetCheckoutForm(){
  const addressInput = document.getElementById('addressInput');
  if(addressInput) addressInput.value = '';
  if(phoneInput) phoneInput.value = '';
  payMethods.querySelectorAll('.pay-method').forEach(el=>el.classList.remove('selected'));
  payMethods.querySelectorAll('input[name=paymentMethod]').forEach(i=>i.checked = false);
  Object.values(payExtras).forEach(el=>{ if(el) el.classList.remove('show'); });
  refreshCheckoutButton();
}

document.getElementById('receiptCloseBtn').addEventListener('click', ()=>{
  drawerReceipt.classList.remove('show');
  resetCheckoutForm();
  closeDrawer();
});

document.getElementById('checkoutBtn').addEventListener('click', e=>{
  e.preventDefault();
  if(Object.keys(cart).length===0){ showToast('Your box is empty'); return; }

  const isAuthenticated = document.body.dataset.authenticated === 'true';
  if(!isAuthenticated){
    showToast('Please log in to checkout');
    setTimeout(()=>{ window.location.href = '/login/?next=/'; }, 700);
    return;
  }

  const branchSelect = document.getElementById('branchSelect');
  const addressInput = document.getElementById('addressInput');

  const branchId = branchSelect ? branchSelect.value : '';
  const address = addressInput ? addressInput.value.trim() : '';
  const phone = phoneInput ? phoneInput.value.trim() : '';
  const paymentMethod = getSelectedPaymentMethod();

  if(!branchId){ showToast('Please select a branch'); return; }
  if(!address){ showToast('Please add a delivery address'); addressInput.focus(); return; }
  if(!/^\d{10}$/.test(phone)){ showToast('Enter a valid 10-digit phone number'); phoneInput.focus(); return; }
  if(!paymentMethod){ showToast('Please choose a payment method'); return; }

  const items = Object.entries(cart).map(([id,qty])=>({id, qty}));
  const csrfToken = document.querySelector('#csrfForm [name=csrfmiddlewaretoken]').value;

  const processingLabel = paymentMethod === 'PHONEPE' ? 'Setting up your PhonePe payment…'
    : 'Placing your order…';
  payProcessingText.textContent = processingLabel;
  payProcessing.classList.add('show');

  const startedAt = Date.now();
  const MIN_WAIT_MS = 1100; // gives the payment step a real, trustworthy feel

  fetch('/checkout/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': csrfToken,
    },
    body: JSON.stringify({
      items, branch_id: branchId, address, phone,
      payment_method: paymentMethod,
    }),
  })
    .then(res => res.json().then(data => ({ ok: res.ok, data })))
    .then(({ ok, data }) => {
      if(ok && data.ok && paymentMethod === 'PHONEPE'){
        // Hand off to the server-rendered PhonePe checkout page — it
        // needs a real page load, not an AJAX response, to open the
        // gateway's hosted payment screen.
        window.location.href = `/pay/${data.order_id}/`;
        return;
      }
      const wait = Math.max(0, MIN_WAIT_MS - (Date.now() - startedAt));
      setTimeout(()=>{
        payProcessing.classList.remove('show');
        if(ok && data.ok){
          cart = {};
          persistCart();
          updateCartUI();
          showReceipt(data);
        } else {
          showToast(data.error || 'Something went wrong. Please try again.');
        }
      }, wait);
    })
    .catch(()=>{
      payProcessing.classList.remove('show');
      showToast('Network error — please try again');
    });
});

updateCartUI();

/* ============ MOBILE MENU ============ */
const mobileMenu = document.getElementById('mobileMenu');
function closeMobileMenu(){ mobileMenu.classList.remove('open'); }
document.getElementById('burgerBtn').addEventListener('click', ()=>{
  mobileMenu.classList.toggle('open');
});
mobileMenu.querySelectorAll('a').forEach(a=>a.addEventListener('click', closeMobileMenu));

/* ============ SEARCH (simple demo) ============ */
document.getElementById('searchBtn').addEventListener('click', ()=>{
  const q = prompt('Search MeatBox for a cut (e.g. "prawns", "mutton chops")');
  if(!q) return;
  const found = PRODUCTS.find(p=>p.name.toLowerCase().includes(q.toLowerCase()));
  if(found){
    activeCat = found.cat;
    tabbar.querySelectorAll('.tab').forEach(t=>t.classList.toggle('active', t.dataset.cat===found.cat));
    renderProducts();
    document.getElementById('shop').scrollIntoView({behavior:'smooth'});
    showToast('Found: '+found.name);
  } else {
    showToast('No match for "'+q+'"');
  }
});

/* ============ CATEGORY DEEP-LINKS ============ */
document.querySelectorAll('a[href="#chicken"], a[href="#mutton"], a[href="#seafood"]').forEach(a=>{
  a.addEventListener('click', e=>{
    e.preventDefault();
    const cat = a.getAttribute('href').slice(1);
    activeCat = cat;
    tabbar.querySelectorAll('.tab').forEach(t=>t.classList.toggle('active', t.dataset.cat===cat));
    renderProducts();
    document.getElementById('shop').scrollIntoView({behavior:'smooth'});
    closeMobileMenu();
  });
});

/* ============ HEADER SHRINK ON SCROLL ============ */
const header = document.getElementById('siteHeader');
window.addEventListener('scroll', ()=>{
  header.classList.toggle('shrink', window.scrollY > 40);
}, {passive:true});

/* ============ SCROLL REVEAL ============ */
const io = new IntersectionObserver((entries)=>{
  entries.forEach(e=>{
    if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); }
  });
}, {threshold:0.15});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

/* re-observe product grid reveal each time it re-renders (category switch) */
const gridObserver = new MutationObserver(()=>{
  document.getElementById('prodGrid').classList.add('in');
});
gridObserver.observe(prodGrid, {childList:true});
