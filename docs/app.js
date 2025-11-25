function calcMaterialCostPerPiece({
  product_weight_g,
  cavity,
  sr_weight_g,
  loss_rate,
  material_price_per_kg,
  can_recycle,
  crush_price_per_kg = 0,
  scrap_price_per_kg = 0,
}) {
  const product_weight_shot_kg = (product_weight_g * cavity) / 1000.0;
  const sr_weight_shot_kg = sr_weight_g / 1000.0;

  let material_cost_per_shot;
  if (can_recycle) {
    material_cost_per_shot =
      product_weight_shot_kg * (1 + loss_rate) * material_price_per_kg +
      sr_weight_shot_kg * crush_price_per_kg;
  } else {
    material_cost_per_shot =
      (product_weight_shot_kg + sr_weight_shot_kg) * (1 + loss_rate) * material_price_per_kg +
      sr_weight_shot_kg * scrap_price_per_kg;
  }

  return material_cost_per_shot / cavity;
}

function $(id) {
  return document.getElementById(id);
}

function setDisabled(id, disabled) {
  const el = $(id);
  if (!el) return;
  el.disabled = disabled;
}

function formatKRW(n) {
  return new Intl.NumberFormat('ko-KR', { maximumFractionDigits: 6 }).format(n);
}

window.addEventListener('DOMContentLoaded', () => {
  const canRecycleEl = $('can_recycle');
  const crushEl = $('crush_price_per_kg');
  const scrapEl = $('scrap_price_per_kg');
  const errorEl = $('error');
  const resultEl = $('result');

  function syncRecycle() {
    const can = canRecycleEl.checked;
    crushEl.disabled = !can ? true : false;
    scrapEl.disabled = can ? true : false;
  }

  canRecycleEl.addEventListener('change', syncRecycle);
  syncRecycle();

  $('reset_btn').addEventListener('click', () => {
    $('product_weight_g').value = '50';
    $('cavity').value = '2';
    $('sr_weight_g').value = '20';
    $('loss_rate').value = '0.03';
    $('material_price_per_kg').value = '3000';
    $('can_recycle').checked = true;
    $('crush_price_per_kg').value = '500';
    $('scrap_price_per_kg').value = '87';
    syncRecycle();
    errorEl.hidden = true;
    resultEl.textContent = '제품 1EA 재료비: - 원/EA';
  });

  $('calc_btn').addEventListener('click', () => {
    errorEl.hidden = true;
    resultEl.textContent = '계산 중...';

    try {
      const product_weight_g = parseFloat($('product_weight_g').value);
      const cavity = parseInt($('cavity').value, 10);
      const sr_weight_g = parseFloat($('sr_weight_g').value);
      const loss_rate = parseFloat($('loss_rate').value);
      const material_price_per_kg = parseFloat($('material_price_per_kg').value);
      const can_recycle = $('can_recycle').checked;
      const crush_price_per_kg = parseFloat($('crush_price_per_kg').value || '0');
      const scrap_price_per_kg = parseFloat($('scrap_price_per_kg').value || '0');

      if ([product_weight_g, sr_weight_g, loss_rate, material_price_per_kg].some(Number.isNaN) ||
          Number.isNaN(cavity)) {
        throw new Error('입력값을 확인하세요 (숫자)');
      }
      if (cavity <= 0) throw new Error('CVT는 1 이상이어야 합니다.');
      if (loss_rate < 0) throw new Error('LOSS율은 0 이상이어야 합니다.');
      if (material_price_per_kg < 0) throw new Error('재료단가는 0 이상이어야 합니다.');

      const cost = calcMaterialCostPerPiece({
        product_weight_g,
        cavity,
        sr_weight_g,
        loss_rate,
        material_price_per_kg,
        can_recycle,
        crush_price_per_kg,
        scrap_price_per_kg,
      });

      resultEl.textContent = `제품 1EA 재료비: ${formatKRW(cost)} 원/EA`;
    } catch (e) {
      errorEl.textContent = e.message || String(e);
      errorEl.hidden = false;
      resultEl.textContent = '제품 1EA 재료비: - 원/EA';
    }
  });
});
