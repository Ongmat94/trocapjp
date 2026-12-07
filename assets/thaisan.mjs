// TroCapJP v3 - Tính trọn gói Thai sản, Mama Ikukyu, Sango Papa Ikukyu & Jido Teate
// Nguồn: Bộ Y tế, Lao động và Phúc lợi Nhật Bản (MHLW) & Hello Work

(function () {
  const form = document.getElementById('thaisanForm');
  const resultBox = document.getElementById('thaisanResult');
  const extraToggle = document.getElementById('bothTake14Days');
  const extraGroup = document.getElementById('extraDaysGroup');
  const refreshExtra = () => {
    extraGroup.hidden = !extraToggle.checked;
    for (const input of extraGroup.querySelectorAll('input')) input.disabled = extraGroup.hidden;
  };
  extraToggle.addEventListener('change', refreshExtra);
  form.addEventListener('input', () => { resultBox.hidden = true; });
  refreshExtra();
  form.querySelector('[type="submit"]').disabled = false;
  const copyBtn = document.getElementById('copyTsBtn');
  const copyFeedback = document.getElementById('copyTsFeedback');

  const IKUKYU_MONTHLY_WAGE_CAP = 460000;
  let lastSummaryText = '';

  function formatJPY(amount) {
    return Math.round(amount).toLocaleString('ja-JP') + ' 円';
  }

  function formatMan(amount) {
    return (amount / 10000).toFixed(1).replace('.0', '') + ' man';
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();

    const momSalaryMan = parseFloat(document.getElementById('momSalary').value) || 0;
    const momShakai = document.getElementById('momShakai').checked;
    const momIkukyuMonths = parseInt(document.getElementById('momIkukyuMonths').value, 10) || 0;
    const babyCount = parseInt(document.getElementById('babyCount').value, 10) || 1;

    const dadSalaryMan = parseFloat(document.getElementById('dadSalary').value) || 0;
    const dadDays = parseInt(document.getElementById('dadDays').value, 10) || 0;
    const bothTake14Days = document.getElementById('bothTake14Days').checked;
    const childOrder = Number(document.getElementById('childOrder').value);
    const momExtraDays = Number(document.getElementById('momExtraDays').value);
    const dadExtraDays = Number(document.getElementById('dadExtraDays').value);

    const birthLumpSum = 500000 * babyCount;

    let maternityAllowance = 0;
    const maternityDays = babyCount > 1 ? 154 : 98;
    if (momShakai && momSalaryMan > 0) {
      const momDailyStd = (momSalaryMan * 10000) / 30;
      maternityAllowance = Math.round(momDailyStd * (2 / 3) * maternityDays);
    }

    let mamaIkukyuTotal = 0;
    let mamaExtra13 = 0;
    if (momIkukyuMonths > 0 && momSalaryMan > 0) {
      const cappedMomWage = Math.min(momSalaryMan * 10000, IKUKYU_MONTHLY_WAGE_CAP);
      const months67 = Math.min(momIkukyuMonths, 6);
      const months50 = Math.max(0, momIkukyuMonths - 6);
      mamaIkukyuTotal = Math.round(cappedMomWage * 0.67 * months67 + cappedMomWage * 0.5 * months50);
      if (bothTake14Days) {
        mamaExtra13 = Math.round((cappedMomWage / 30) * 0.13 * Math.min(momExtraDays, momIkukyuMonths * 30));
      }
    }

    let papaIkukyuBase = 0;
    let papaExtra13 = 0;
    if (dadDays > 0 && dadSalaryMan > 0) {
      const cappedDadWage = Math.min(dadSalaryMan * 10000, IKUKYU_MONTHLY_WAGE_CAP);
      const validDadDays = Math.min(dadDays, 28);
      papaIkukyuBase = Math.round((cappedDadWage / 30) * 0.67 * validDadDays);
      if (bothTake14Days) {
        papaExtra13 = Math.round((cappedDadWage / 30) * 0.13 * Math.min(dadExtraDays, validDadDays));
      }
    }

    let jidoMonthly = 0;
    for (let index = 0; index < babyCount; index++) {
      jidoMonthly += childOrder + index >= 3 ? 30000 : 15000;
    }
    const jidoFirstYear = jidoMonthly * 12;

    const grandTotal =
      birthLumpSum +
      maternityAllowance +
      mamaIkukyuTotal +
      mamaExtra13 +
      papaIkukyuBase +
      papaExtra13 +
      jidoFirstYear;

    document.getElementById('tsTotal').textContent = formatJPY(grandTotal);
    document.getElementById('tsSub').textContent =
      'Tương đương khoảng ' + formatMan(grandTotal) + ' yên theo kỳ nghỉ đã chọn, với 12 tháng trợ cấp trẻ em.';

    // Build Visual Ratio Bar
    const segments = [
      { label: 'Tiền sinh con', val: birthLumpSum, color: '#047857' },
      { label: 'Nghỉ thai sản', val: maternityAllowance, color: '#10b981' },
      { label: 'Mama Ikukyu', val: mamaIkukyuTotal + mamaExtra13, color: '#0d9488' },
      { label: 'Papa Ikukyu', val: papaIkukyuBase + papaExtra13, color: '#ea580c' },
      { label: 'Jido Teate', val: jidoFirstYear, color: '#f59e0b' }
    ].filter(s => s.val > 0);

    const barEl = document.getElementById('tsVisualBar');
    const legendEl = document.getElementById('tsVisualLegend');

    barEl.innerHTML = segments.map(s => {
      const pct = ((s.val / grandTotal) * 100).toFixed(1);
      return `<div class="bar-seg" style="width: ${pct}%; background: ${s.color};" title="${s.label}: ${pct}%"></div>`;
    }).join('');

    legendEl.innerHTML = segments.map(s => {
      const pct = Math.round((s.val / grandTotal) * 100);
      return `<span class="legend-item"><span class="legend-dot" style="background:${s.color};"></span>${s.label} (${pct}%)</span>`;
    }).join('');

    document.getElementById('tsBreakdown').innerHTML = `
      <div class="breakdown-row">
        <span>1. Tiền hỗ trợ sinh con (出産育児一時金 × ${babyCount} bé)</span>
        <strong>${formatJPY(birthLumpSum)}</strong>
      </div>
      <div class="breakdown-row">
        <span>2. Trợ cấp nghỉ thai sản (${momShakai ? maternityDays + ' ngày' : 'Không áp dụng'})</span>
        <strong>${formatJPY(maternityAllowance)}</strong>
      </div>
      <div class="breakdown-row">
        <span>3. Mama Ikukyu (${momIkukyuMonths} tháng: 67% / 50%)</span>
        <strong>${formatJPY(mamaIkukyuTotal)}</strong>
      </div>
      ${mamaExtra13 > 0 ? `
      <div class="breakdown-row">
        <span>&nbsp;&nbsp;↳ Thưởng thêm 13% cho mẹ (tối đa 28 ngày)</span>
        <strong style="color: var(--success);">+${formatJPY(mamaExtra13)}</strong>
      </div>` : ''}
      <div class="breakdown-row">
        <span>4. Sango Papa Ikukyu (${dadDays} ngày: 67%)</span>
        <strong>${formatJPY(papaIkukyuBase)}</strong>
      </div>
      ${papaExtra13 > 0 ? `
      <div class="breakdown-row">
        <span>&nbsp;&nbsp;↳ Thưởng thêm 13% cho bố (tối đa 28 ngày)</span>
        <strong style="color: var(--success);">+${formatJPY(papaExtra13)}</strong>
      </div>` : ''}
      <div class="breakdown-row">
        <span>5. Tiền trẻ em Jido Teate (Năm đầu: ${formatJPY(jidoMonthly)}/tháng)</span>
        <strong>${formatJPY(jidoFirstYear)}</strong>
      </div>
    `;

    lastSummaryText =
      `[TroCapJP] Ước tính trợ cấp Thai sản & Ikukyu theo thời gian đã chọn:
` +
      `- Tổng cộng: ${formatJPY(grandTotal)} (~${formatMan(grandTotal)} yên)
` +
      `- Hỗ trợ sinh con: ${formatJPY(birthLumpSum)}
` +
      `- Nghỉ thai sản: ${formatJPY(maternityAllowance)}
` +
      `- Mama Ikukyu: ${formatJPY(mamaIkukyuTotal + mamaExtra13)}
` +
      `- Papa Ikukyu: ${formatJPY(papaIkukyuBase + papaExtra13)}
` +
      `- Jido Teate năm đầu: ${formatJPY(jidoFirstYear)}
` +
      `Tính thử tại: ${location.origin}${location.pathname}`;

    copyFeedback.textContent = '';
    resultBox.hidden = false;
    resultBox.focus({ preventScroll: true });
    resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });

  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      if (!lastSummaryText) return;
      if (!navigator.clipboard) {
        copyFeedback.textContent = 'Trình duyệt chưa hỗ trợ sao chép tại đây.';
        return;
      }
      navigator.clipboard.writeText(lastSummaryText).then(function () {
        copyFeedback.textContent = 'Đã sao chép kết quả!';
        setTimeout(function () { copyFeedback.textContent = ''; }, 2500);
      }).catch(function () {
        copyFeedback.textContent = 'Không sao chép được. Bạn có thể chọn và sao chép bảng kết quả.';
      });
    });
  }
})();
