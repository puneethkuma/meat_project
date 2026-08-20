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
const PRODUCTS = [
  // Chicken
  {id:'c1',cat:'chicken',name:'Chicken Curry Cut',meta:'Bone-in · 500g',price:239,was:279,icon:'curry_chicken',tag:'Bestseller',qtyInfo:'8–10 pieces | Serves 2–3'},
  {id:'c2',cat:'chicken',name:'Boneless Chicken Breast',meta:'Skinless · 450g',price:319,was:349,icon:'breast',tag:'High Protein',qtyInfo:'2–3 fillets | Serves 2–3'},
  {id:'c3',cat:'chicken',name:'Chicken Drumsticks',meta:'8 pcs · 500g',price:229,was:249,icon:'drumstick',tag:"Kids' Favourite",qtyInfo:'8 pieces | Serves 2–3'},
  {id:'c4',cat:'chicken',name:'Chicken Wings',meta:'12 pcs · 450g',price:199,was:219,icon:'wing',tag:'Party Pack',qtyInfo:'12 pieces | Serves 2–3'},
  {id:'c5',cat:'chicken',name:'Chicken Keema (Mince)',meta:'Ground · 500g',price:259,was:279,icon:'mince',tag:'Fresh Ground',qtyInfo:'500g mince | Serves 3–4'},
  {id:'c6',cat:'chicken',name:'Whole Chicken, Skinless',meta:'Cleaned · 1kg',price:279,was:309,icon:'wholebird',tag:'Family Pack',qtyInfo:'1 whole bird | Serves 4–5'},
  {id:'c7',cat:'chicken',name:'Chicken Lollipop',meta:'10 pcs · 400g',price:249,was:269,icon:'drumstick',tag:'Ready To Fry',qtyInfo:'10 pieces | Serves 2–3'},
  {id:'c8',cat:'chicken',name:'Boneless Chicken Cubes',meta:'Curry-ready · 500g',price:329,was:359,icon:'breast',tag:'Trending',qtyInfo:'Curry-cut cubes | Serves 2–3'},

  // Mutton
  {id:'m1',cat:'mutton',name:'Mutton Curry Cut',meta:'Bone-in · 500g',price:549,was:599,icon:'mutton_curry',tag:'Bestseller',qtyInfo:'10–12 pieces | Serves 2–3'},
  {id:'m2',cat:'mutton',name:'Boneless Mutton Cubes',meta:'Curry-ready · 500g',price:629,was:669,icon:'mutton_curry',tag:'Premium',qtyInfo:'Curry-cut cubes | Serves 2–3'},
  {id:'m3',cat:'mutton',name:'Mutton Chops',meta:'8 pcs · 500g',price:589,was:629,icon:'chops',tag:'Grill Special',qtyInfo:'8 pieces | Serves 2–3'},
  {id:'m4',cat:'mutton',name:'Mutton Liver',meta:'Cleaned · 400g',price:329,was:359,icon:'liver',tag:'Iron Rich',qtyInfo:'400g | Serves 2'},
  {id:'m5',cat:'mutton',name:'Mutton Keema (Mince)',meta:'Ground · 500g',price:569,was:609,icon:'mutton_mince',tag:'Fresh Ground',qtyInfo:'500g mince | Serves 3–4'},
  {id:'m6',cat:'mutton',name:'Mutton Ribs',meta:'Bone-in · 500g',price:559,was:599,icon:'chops',tag:'Slow Cook',qtyInfo:'8–10 pieces | Serves 2–3'},

  // Seafood
  {id:'s1',cat:'seafood',name:'Tiger Prawns',meta:'Deveined · 400g',price:449,was:499,icon:'prawn',tag:'Bestseller',qtyInfo:'20–25 pieces | Serves 2–3'},
  {id:'s2',cat:'seafood',name:'Pomfret, Whole Cleaned',meta:'2 pcs · 500g',price:479,was:519,icon:'pomfret',tag:'Coastal Pick',qtyInfo:'2 pieces | Serves 2'},
  {id:'s3',cat:'seafood',name:'Rohu Curry Cut',meta:'Bone-in · 600g',price:229,was:259,icon:'rohu',tag:'Everyday Value',qtyInfo:'6–8 pieces | Serves 2–3'},
  {id:'s4',cat:'seafood',name:'Basa Fish Fillet',meta:'Boneless · 450g',price:339,was:369,icon:'fillet',tag:'Boneless',qtyInfo:'3–4 fillets | Serves 2–3'},
  {id:'s5',cat:'seafood',name:'Mud Crab',meta:'Live-cleaned · 500g',price:519,was:559,icon:'crab',tag:'Limited Stock',qtyInfo:'1–2 crabs | Serves 2'},
  {id:'s6',cat:'seafood',name:'Surmai (King Fish) Steaks',meta:'Sliced · 500g',price:599,was:649,icon:'surmai',tag:'Premium',qtyInfo:'4–5 steaks | Serves 2–3'},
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

/* Returns the markup for the Add button OR the − qty + control,
   depending on whether the product is currently in the cart. */
function qtyControlMarkup(p){
  const qty = cart[p.id] || 0;
  if(qty > 0){
    return `
      <div class="qty-control">
        <button class="qty-btn qty-minus" data-id="${p.id}" aria-label="Decrease quantity">−</button>
        <span class="qty-value">${qty}</span>
        <button class="qty-btn qty-plus" data-id="${p.id}" aria-label="Increase quantity">+</button>
      </div>`;
  }
  return `<button class="add-btn" data-id="${p.id}">Add</button>`;
}

/* Re-renders just the qty area of a single product card, so cart
   changes made elsewhere (e.g. removing from the drawer) stay in sync
   with whatever card is currently on screen. */
function refreshProductCardQty(id){
  const slot = prodGrid.querySelector(`.qty-slot[data-id="${id}"]`);
  if(!slot) return;
  const p = PRODUCTS.find(x=>x.id===id);
  if(!p) return;
  slot.innerHTML = qtyControlMarkup(p);
}

function renderProducts(){
  const items = PRODUCTS.filter(p=>p.cat===activeCat);
  prodGrid.innerHTML = items.map(p=>`
    <div class="prod-card" data-id="${p.id}">
      <div class="prod-media">
        <svg class="prod-stamp" viewBox="0 0 100 100"><circle class="stamp-ring-outer" cx="50" cy="50" r="46" stroke-width="3"/><circle class="stamp-ring-dash" cx="50" cy="50" r="38" stroke-width="1.6"/><path id="pt${p.id}" d="M20 55 A 30 30 0 0 1 80 55" fill="none"/><text class="stamp-text-sm" style="font-size:8px;letter-spacing:1px"><textPath href="#pt${p.id}" startOffset="50%" text-anchor="middle">FRESH CUT</textPath></text></svg>
        ${ICONS[p.icon]}
      </div>
      <div class="prod-body">
        <span class="prod-tag mono">${p.tag}</span>
        <h3 class="prod-name">${p.name}</h3>
        <span class="prod-meta">${p.meta}</span>
        <span class="prod-qtyinfo">${p.qtyInfo || ''}</span>
        <div class="prod-foot">
          <span class="prod-price">₹${p.price}</span>
          <div class="qty-slot" data-id="${p.id}">${qtyControlMarkup(p)}</div>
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
function incrementCartItem(id){
  cart[id] = (cart[id]||0) + 1;
  persistCart();
  updateCartUI();
}
function decrementCartItem(id){
  if(!cart[id]) return;
  cart[id] -= 1;
  if(cart[id] <= 0) delete cart[id];
  persistCart();
  updateCartUI();
}
function removeFromCart(id){
  delete cart[id];
  persistCart();
  updateCartUI();
  refreshProductCardQty(id);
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
  } else {
    let total = 0;
    drawerBody.innerHTML = entries.map(([id,qty])=>{
      const p = PRODUCTS.find(x=>x.id===id);
      total += p.price*qty;
      return `
        <div class="cart-item">
          <div class="ci-icon">${ICONS[p.icon]}</div>
          <div class="ci-info">
            <div class="ci-name">${p.name}</div>
            <div class="ci-meta">₹${p.price} each</div>
          </div>
          <div class="ci-actions">
            <div class="qty-control">
              <button class="qty-btn qty-minus" data-id="${id}" aria-label="Decrease quantity">−</button>
              <span class="qty-value">${qty}</span>
              <button class="qty-btn qty-plus" data-id="${id}" aria-label="Increase quantity">+</button>
            </div>
            <button class="ci-remove" data-id="${id}">Remove</button>
          </div>
        </div>
      `;
    }).join('');
    drawerTotal.textContent = '₹'+total;
  }
  refreshCheckoutButton();

  // Keep whichever product cards are currently on screen in sync, no
  // matter where the cart was changed (product grid, cart drawer, or
  // a full clear after checkout).
  document.querySelectorAll('#prodGrid .qty-slot').forEach(slot=>{
    refreshProductCardQty(slot.dataset.id);
  });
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
    checkoutBtnEl.textContent = `Pay ₹${total} with PhonePe`;
  }
}

prodGrid.addEventListener('click', e=>{
  const addBtn = e.target.closest('.add-btn');
  if(addBtn){
    addToCart(addBtn.dataset.id);
    refreshProductCardQty(addBtn.dataset.id);
    return;
  }
  const plusBtn = e.target.closest('.qty-plus');
  if(plusBtn){
    incrementCartItem(plusBtn.dataset.id);
    refreshProductCardQty(plusBtn.dataset.id);
    return;
  }
  const minusBtn = e.target.closest('.qty-minus');
  if(minusBtn){
    decrementCartItem(minusBtn.dataset.id);
    refreshProductCardQty(minusBtn.dataset.id);
    return;
  }
});

drawerBody.addEventListener('click', e=>{
  const removeBtn = e.target.closest('.ci-remove');
  if(removeBtn){
    removeFromCart(removeBtn.dataset.id);
    return;
  }
  const plusBtn = e.target.closest('.qty-plus');
  if(plusBtn){
    incrementCartItem(plusBtn.dataset.id);
    return;
  }
  const minusBtn = e.target.closest('.qty-minus');
  if(minusBtn){
    decrementCartItem(minusBtn.dataset.id);
    return;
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
  const pincodeInput = document.getElementById('pincodeInput');
  if(pincodeInput) pincodeInput.value = '';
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

  const pincodeInput = document.getElementById('pincodeInput');
  const addressInput = document.getElementById('addressInput');

  const pincode = pincodeInput ? pincodeInput.value.trim() : '';
  const address = addressInput ? addressInput.value.trim() : '';
  const phone = phoneInput ? phoneInput.value.trim() : '';
  const paymentMethod = getSelectedPaymentMethod();

  if(!pincode){ showToast('Please add your delivery pincode/area'); pincodeInput.focus(); return; }
  if(!address){ showToast('Please add a delivery address'); addressInput.focus(); return; }
  if(!/^\d{10}$/.test(phone)){ showToast('Enter a valid 10-digit phone number'); phoneInput.focus(); return; }
  if(!paymentMethod){ showToast('Please choose a payment method'); return; }

  const items = Object.entries(cart).map(([id,qty])=>({id, qty}));
  const csrfToken = document.querySelector('#csrfForm [name=csrfmiddlewaretoken]').value;

  const processingLabel = paymentMethod === 'PHONEPE' ? 'Taking you to PhonePe…'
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
      items, pincode, address, phone,
      payment_method: paymentMethod,
    }),
  })
    .then(res => res.json().then(data => ({ ok: res.ok, data })))
    .then(({ ok, data }) => {
      // PhonePe orders leave the page entirely, so skip the min-wait
      // delay and hand off to the gateway right away.
      if(ok && data.ok && data.payment_required){
        // Don't touch the cart here — PhonePe hasn't been paid yet.
        // It's only cleared once payment_return confirms COMPLETED.
        window.location.href = data.payment_url;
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
