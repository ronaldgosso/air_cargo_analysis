// Global Air Cargo Intelligence Suite - Core Logic Engine
// Grounded in Boeing WACF 2024-2043 and JATM Literature

document.addEventListener('DOMContentLoaded', () => {
  // Chart.js Dark Mode Defaults
  Chart.defaults.color = '#94A3B8';
  Chart.defaults.borderColor = '#1E3158';
  Chart.defaults.font.family = "'Inter', sans-serif";

  // Data Store
  const historicalTraffic = [
    { year: 2013, sched: 196426, nonSched: 12244, total: 208670 },
    { year: 2014, sched: 208730, nonSched: 11104, total: 219834 },
    { year: 2015, sched: 213872, nonSched: 11520, total: 225392 },
    { year: 2016, sched: 223505, nonSched: 12313, total: 235818 },
    { year: 2017, sched: 245178, nonSched: 14132, total: 259311 },
    { year: 2018, sched: 252733, nonSched: 18337, total: 271070 },
    { year: 2019, sched: 244762, nonSched: 18464, total: 263226 },
    { year: 2020, sched: 206900, nonSched: 33841, total: 240741 },
    { year: 2021, sched: 242672, nonSched: 41928, total: 284600 },
    { year: 2022, sched: 225486, nonSched: 40998, total: 266484 },
    { year: 2023, sched: 229482, nonSched: 34564, total: 264046 }
  ];

  const regionalData = [
    { region: 'Asia Pacific', total2013: 72718, total2019: 86378, total2020: 74298, total2021: 88046, total2023: 81994, cagr: '1.2%' },
    { region: 'North America', total2013: 51134, total2019: 64334, total2020: 66913, total2021: 77001, total2023: 72102, cagr: '3.5%' },
    { region: 'Europe', total2013: 44146, total2019: 54155, total2020: 45838, total2021: 55686, total2023: 53715, cagr: '2.0%' },
    { region: 'Middle East', total2013: 22978, total2019: 33234, total2020: 29925, total2021: 36313, total2023: 33454, cagr: '3.8%' },
    { region: 'Latin America', total2013: 5805, total2019: 7547, total2020: 6607, total2021: 6205, total2023: 7587, cagr: '2.7%' },
    { region: 'Russia & Central Asia', total2013: 6117, total2019: 10267, total2020: 11230, total2021: 13802, total2023: 6675, cagr: '0.9%' },
    { region: 'Africa', total2013: 3143, total2019: 4616, total2020: 4569, total2021: 5933, total2023: 5842, cagr: '6.4%' },
    { region: 'South Asia', total2013: 2629, total2019: 2695, total2020: 1362, total2021: 1614, total2023: 2677, cagr: '0.2%' }
  ];

  const corridorData = [
    { flow: 'Domestic India', base: 1.5, added: 4.3, total: 5.8, cagr: 7.0 },
    { flow: 'South Asia - East Asia', base: 2.6, added: 7.5, total: 10.1, cagr: 7.0 },
    { flow: 'Africa - East Asia', base: 5.3, added: 10.9, total: 16.2, cagr: 5.7 },
    { flow: 'Domestic China', base: 7.9, added: 15.3, total: 23.2, cagr: 5.5 },
    { flow: 'Intra-East Asia & Oceania', base: 13.2, added: 24.1, total: 37.3, cagr: 5.3 },
    { flow: 'East Asia - North America', base: 55.4, added: 71.0, total: 126.4, cagr: 4.2 },
    { flow: 'East Asia - Europe', base: 47.5, added: 57.0, total: 104.5, cagr: 4.0 },
    { flow: 'South Asia - Europe', base: 2.6, added: 3.1, total: 5.7, cagr: 3.9 },
    { flow: 'Africa - Europe', base: 5.3, added: 5.3, total: 10.6, cagr: 3.5 },
    { flow: 'Latin America - Europe', base: 10.6, added: 8.2, total: 18.8, cagr: 2.9 },
    { flow: 'North America Domestic', base: 26.4, added: 19.7, total: 46.1, cagr: 2.8 },
    { flow: 'Latin America - North America', base: 10.6, added: 7.5, total: 18.1, cagr: 2.7 },
    { flow: 'Europe - North America', base: 29.0, added: 19.5, total: 48.5, cagr: 2.6 },
    { flow: 'Intra-Europe', base: 2.6, added: 1.5, total: 4.1, cagr: 2.3 }
  ];

  const carrierModelData = [
    { model: 'Express Carriers', revenue: 69.12, share: 48, traffic: 18, yield: 1.45, color: '#00D2FF' },
    { model: 'Combination Carriers', revenue: 46.08, share: 32, traffic: 45, yield: 0.39, color: '#2563EB' },
    { model: 'All-Cargo Carriers', revenue: 14.40, share: 10, traffic: 27, yield: 0.20, color: '#8B5CF6' },
    { model: 'Passenger Belly Only', revenue: 14.40, share: 10, traffic: 10, yield: 0.55, color: '#F59E0B' }
  ];

  // 1. Navigation / Tab Switching
  const navButtons = document.querySelectorAll('.nav-item');
  const tabPanes = document.querySelectorAll('.tab-pane');
  const pageTitle = document.getElementById('page-title');
  const pageSubtitle = document.getElementById('page-subtitle');
  const regionFilterWrapper = document.getElementById('region-filter-wrapper');

  const tabMeta = {
    'tab-overview': {
      title: 'Global Overview & Traffic Resilience',
      subtitle: 'Historical air cargo performance across macroeconomic shocks (2013-2023)',
      showFilter: true
    },
    'tab-corridors': {
      title: 'Trade Corridors & Twenty-Year Forecasts',
      subtitle: 'Corridor expansion, manufacturing hub transitions, and trade flow imbalances (2024-2043)',
      showFilter: false
    },
    'tab-carriers': {
      title: 'Carrier Business Models & Fleet Evolution',
      subtitle: 'Global revenue splits ($144B), pricing yield spreads, and 2,845 projected freighter deliveries',
      showFilter: false
    },
    'tab-simulator': {
      title: 'Strategic Sensitivity Simulator',
      subtitle: 'Dynamic What-If testing of jet fuel price shifts on carrier operating margins',
      showFilter: false
    }
  };

  navButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      navButtons.forEach(b => b.classList.remove('active'));
      tabPanes.forEach(p => p.classList.remove('active'));

      btn.classList.add('active');
      const targetTab = btn.getAttribute('data-tab');
      const targetPane = document.getElementById(targetTab);
      if (targetPane) targetPane.classList.add('active');

      const meta = tabMeta[targetTab];
      if (meta) {
        pageTitle.textContent = meta.title;
        pageSubtitle.textContent = meta.subtitle;
        regionFilterWrapper.style.display = meta.showFilter ? 'flex' : 'none';
      }
    });
  });

  // 2. Render Historical Table
  const tableBody = document.getElementById('table-historical-body');
  if (tableBody) {
    tableBody.innerHTML = regionalData.map(row => `
      <tr>
        <td><strong>${row.region}</strong></td>
        <td>${row.total2013.toLocaleString()}</td>
        <td>${row.total2019.toLocaleString()}</td>
        <td>${row.total2020.toLocaleString()}</td>
        <td>${row.total2021.toLocaleString()}</td>
        <td>${row.total2023.toLocaleString()}</td>
        <td>${row.cagr}</td>
      </tr>
    `).join('');
  }

  // 3. Chart 1: Historical Traffic Area Chart
  const ctxHist = document.getElementById('chart-historical-traffic');
  if (ctxHist) {
    new Chart(ctxHist, {
      type: 'line',
      data: {
        labels: historicalTraffic.map(d => d.year),
        datasets: [
          {
            label: 'Scheduled Cargo',
            data: historicalTraffic.map(d => d.sched),
            fill: true,
            backgroundColor: 'rgba(0, 210, 255, 0.25)',
            borderColor: '#00D2FF',
            borderWidth: 2,
            tension: 0.3
          },
          {
            label: 'Nonscheduled Charter',
            data: historicalTraffic.map(d => d.nonSched),
            fill: true,
            backgroundColor: 'rgba(245, 158, 11, 0.35)',
            borderColor: '#F59E0B',
            borderWidth: 2,
            tension: 0.3
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        scales: {
          x: { grid: { color: '#16264A' } },
          y: {
            stacked: true,
            grid: { color: '#16264A' },
            ticks: {
              callback: value => (value / 1000).toFixed(0) + 'B'
            }
          }
        },
        plugins: {
          legend: { position: 'top', align: 'end' },
          tooltip: {
            callbacks: {
              label: ctx => ` ${ctx.dataset.label}: ${(ctx.raw / 1000).toFixed(1)} Billion CTK`
            }
          }
        }
      }
    });
  }

  // 4. Chart 2: Regional Distribution Bar
  const ctxReg = document.getElementById('chart-regional-distribution');
  if (ctxReg) {
    new Chart(ctxReg, {
      type: 'doughnut',
      data: {
        labels: regionalData.map(r => r.region),
        datasets: [{
          data: regionalData.map(r => r.total2023),
          backgroundColor: [
            '#00D2FF', '#2563EB', '#3B82F6', '#8B5CF6', 
            '#EC4899', '#F59E0B', '#10B981', '#64748B'
          ],
          borderWidth: 1,
          borderColor: '#121F3D'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'right', labels: { boxWidth: 10, font: { size: 10 } } },
          tooltip: {
            callbacks: {
              label: ctx => ` ${(ctx.raw / 1000).toFixed(1)}B CTK (${((ctx.raw / 264046) * 100).toFixed(1)}%)`
            }
          }
        }
      }
    });
  }

  // 5. Chart 3: Corridor 20-Year CAGR
  const ctxCagr = document.getElementById('chart-corridor-cagr');
  if (ctxCagr) {
    const sortedCorridors = [...corridorData].sort((a, b) => b.cagr - a.cagr);
    new Chart(ctxCagr, {
      type: 'bar',
      data: {
        labels: sortedCorridors.map(c => c.flow),
        datasets: [{
          label: '20-Year Projected CAGR (%)',
          data: sortedCorridors.map(c => c.cagr),
          backgroundColor: sortedCorridors.map(c => c.cagr >= 5.0 ? '#00D2FF' : '#2563EB'),
          borderRadius: 4
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: {
            grid: { color: '#16264A' },
            ticks: { callback: v => v + '%' }
          },
          y: { grid: { display: false } }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: { label: ctx => ` CAGR: ${ctx.raw}% per year` }
          }
        }
      }
    });
  }

  // 6. Chart 4: Corridor Volume Base vs Forecast
  const ctxVol = document.getElementById('chart-corridor-volume');
  if (ctxVol) {
    new Chart(ctxVol, {
      type: 'bar',
      data: {
        labels: corridorData.slice(0, 8).map(c => c.flow),
        datasets: [
          {
            label: '2023 Base Volume',
            data: corridorData.slice(0, 8).map(c => c.base),
            backgroundColor: '#1E3A8A',
            borderRadius: 4
          },
          {
            label: 'Added Traffic through 2043',
            data: corridorData.slice(0, 8).map(c => c.added),
            backgroundColor: '#00D2FF',
            borderRadius: 4
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { stacked: true, grid: { display: false } },
          y: {
            stacked: true,
            grid: { color: '#16264A' },
            ticks: { callback: v => v + 'B' }
          }
        },
        plugins: {
          legend: { position: 'top', align: 'end' },
          tooltip: {
            callbacks: { label: ctx => ` ${ctx.dataset.label}: ${ctx.raw} Billion CTK` }
          }
        }
      }
    });
  }

  // 7. Chart 5: Commodity Imbalance Stacked Bar
  const ctxComm = document.getElementById('chart-commodity-split');
  if (ctxComm) {
    new Chart(ctxComm, {
      type: 'bar',
      data: {
        labels: [
          'East Asia to North America (Eastbound)',
          'North America to East Asia (Westbound)',
          'East Asia to Europe (Westbound)',
          'Europe to East Asia (Eastbound)',
          'Latin America to North America (Northbound)'
        ],
        datasets: [
          { label: 'Technology & Electronics', data: [26, 11, 20, 9, 3], backgroundColor: '#00D2FF' },
          { label: 'Machinery & Electrical', data: [26, 23, 43, 34, 8], backgroundColor: '#2563EB' },
          { label: 'Apparel & Textiles', data: [8, 0, 10, 7, 3], backgroundColor: '#EC4899' },
          { label: 'Perishables & Agricultural', data: [0, 13, 4, 17, 72], backgroundColor: '#10B981' },
          { label: 'Chemicals & Materials', data: [7, 19, 8, 16, 0], backgroundColor: '#F59E0B' },
          { label: 'Documents & Small Packages', data: [16, 12, 0, 0, 0], backgroundColor: '#8B5CF6' },
          { label: 'Other General Freight', data: [17, 22, 15, 17, 14], backgroundColor: '#64748B' }
        ]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: {
            stacked: true,
            max: 100,
            grid: { color: '#16264A' },
            ticks: { callback: v => v + '%' }
          },
          y: { stacked: true, grid: { display: false } }
        },
        plugins: {
          legend: { position: 'top', labels: { boxWidth: 10, font: { size: 11 } } },
          tooltip: {
            callbacks: { label: ctx => ` ${ctx.dataset.label}: ${ctx.raw}%` }
          }
        }
      }
    });
  }

  // 8. Chart 6: Carrier Revenue Donut
  const ctxRev = document.getElementById('chart-revenue-split');
  if (ctxRev) {
    new Chart(ctxRev, {
      type: 'doughnut',
      data: {
        labels: carrierModelData.map(c => c.model),
        datasets: [{
          data: carrierModelData.map(c => c.revenue),
          backgroundColor: carrierModelData.map(c => c.color),
          borderWidth: 1,
          borderColor: '#121F3D'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { boxWidth: 10, font: { size: 10 } } },
          tooltip: {
            callbacks: { label: ctx => ` $${ctx.raw} Billion (${((ctx.raw / 144) * 100).toFixed(0)}%)` }
          }
        }
      }
    });
  }

  // 9. Chart 7: Yield Comparison Bar
  const ctxYield = document.getElementById('chart-yield-comparison');
  if (ctxYield) {
    new Chart(ctxYield, {
      type: 'bar',
      data: {
        labels: carrierModelData.map(c => c.model),
        datasets: [{
          label: 'Average Yield ($ USD / CTK)',
          data: carrierModelData.map(c => c.yield),
          backgroundColor: carrierModelData.map(c => c.color),
          borderRadius: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid: { display: false } },
          y: {
            grid: { color: '#16264A' },
            ticks: { callback: v => '$' + v.toFixed(2) }
          }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: { label: ctx => ` Yield: $${ctx.raw.toFixed(2)} per CTK` }
          }
        }
      }
    });
  }

  // 10. Chart 8: Freighter Deliveries Bar
  const ctxFleet = document.getElementById('chart-fleet-deliveries');
  if (ctxFleet) {
    new Chart(ctxFleet, {
      type: 'bar',
      data: {
        labels: ['Standard Body (<40t)', 'Medium Widebody (40-80t)', 'Large Widebody (>80t)'],
        datasets: [{
          label: '20-Year Projected Deliveries',
          data: [1250, 785, 810],
          backgroundColor: ['#00D2FF', '#2563EB', '#8B5CF6'],
          borderRadius: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid: { display: false } },
          y: { grid: { color: '#16264A' } }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: { label: ctx => ` Deliveries: ${ctx.raw.toLocaleString()} aircraft` }
          }
        }
      }
    });
  }

  // 11. Simulator Slider & Sensitivity Curve
  const fuelSlider = document.getElementById('fuel-slider');
  const sliderVal = document.getElementById('slider-val');
  const simFuelShift = document.getElementById('sim-fuel-shift');
  const simMarginMult = document.getElementById('sim-margin-mult');
  const simMarginVal = document.getElementById('sim-margin-val');
  const simMarginFoot = document.getElementById('sim-margin-foot');
  const simSurchargeOffset = document.getElementById('sim-surcharge-offset');

  const baseIndustryMargin = 11.52; // $144B revenue * 8% base margin
  const fuelSteps = [-30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50];
  const marginMultipliers = {
    '-30': 1.15, '-25': 1.12, '-20': 1.10, '-15': 1.07, '-10': 1.05, '-5': 1.02,
    '0': 1.00, '5': 0.98, '10': 0.95, '15': 0.92, '20': 0.90, '25': 0.87,
    '30': 0.85, '35': 0.82, '40': 0.80, '45': 0.77, '50': 0.75
  };

  const ctxCurve = document.getElementById('chart-sensitivity-curve');
  let curveChart = null;

  if (ctxCurve) {
    curveChart = new Chart(ctxCurve, {
      type: 'line',
      data: {
        labels: fuelSteps.map(f => (f > 0 ? `+${f}%` : `${f}%`)),
        datasets: [{
          label: 'Simulated Industry Operating Margin ($B)',
          data: fuelSteps.map(f => (baseIndustryMargin * marginMultipliers[f]).toFixed(2)),
          borderColor: '#00D2FF',
          backgroundColor: 'rgba(0, 210, 255, 0.1)',
          fill: true,
          tension: 0.2,
          pointBackgroundColor: fuelSteps.map(f => f === 0 ? '#F59E0B' : '#00D2FF'),
          pointRadius: fuelSteps.map(f => f === 0 ? 6 : 3)
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid: { color: '#16264A' } },
          y: {
            grid: { color: '#16264A' },
            ticks: { callback: v => '$' + v + 'B' }
          }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: { label: ctx => ` Operating Margin: $${ctx.raw} Billion` }
          }
        }
      }
    });
  }

  function updateSimulation(shift) {
    const mult = marginMultipliers[shift] || 1.0;
    const simMargin = (baseIndustryMargin * mult).toFixed(2);
    const offsetPerKg = (shift * 0.008).toFixed(2);

    sliderVal.textContent = shift > 0 ? `+${shift}%` : `${shift}%`;
    simFuelShift.textContent = shift > 0 ? `+${shift}%` : `${shift}%`;
    simMarginMult.textContent = mult.toFixed(2) + 'x';
    simMarginVal.textContent = `$${simMargin}B`;

    if (shift > 0) {
      simMarginVal.style.color = '#F59E0B';
      simMarginFoot.textContent = `Compressed from $11.52B baseline (${((1 - mult) * 100).toFixed(0)}% decrease)`;
      simSurchargeOffset.textContent = `+$${offsetPerKg}`;
      simSurchargeOffset.style.color = '#00D2FF';
    } else if (shift < 0) {
      simMarginVal.style.color = '#10B981';
      simMarginFoot.textContent = `Expanded from $11.52B baseline (+${((mult - 1) * 100).toFixed(0)}% increase)`;
      simSurchargeOffset.textContent = `$0.00`;
      simSurchargeOffset.style.color = '#94A3B8';
    } else {
      simMarginVal.style.color = '#F1F5F9';
      simMarginFoot.textContent = '8.0% baseline operating margin';
      simSurchargeOffset.textContent = '$0.00';
      simSurchargeOffset.style.color = '#94A3B8';
    }

    if (curveChart) {
      curveChart.data.datasets[0].pointBackgroundColor = fuelSteps.map(f => f === shift ? '#F59E0B' : '#00D2FF');
      curveChart.data.datasets[0].pointRadius = fuelSteps.map(f => f === shift ? 7 : 3);
      curveChart.update();
    }
  }

  if (fuelSlider) {
    fuelSlider.addEventListener('input', e => {
      updateSimulation(parseInt(e.target.value, 10));
    });
  }

  const scenarioButtons = document.querySelectorAll('.btn-scenario');
  scenarioButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      const val = parseInt(btn.getAttribute('data-val'), 10);
      if (fuelSlider) fuelSlider.value = val;
      updateSimulation(val);
    });
  });

  // 12. Region Filter on Overview Tab
  const regionSelect = document.getElementById('region-select');
  if (regionSelect) {
    regionSelect.addEventListener('change', e => {
      const selected = e.target.value;
      const kpiTotal = document.getElementById('kpi-total-ctk');
      const kpiFoot = document.getElementById('kpi-total-foot');
      const kpiSched = document.getElementById('kpi-sched-share');
      const kpiRecovery = document.getElementById('kpi-recovery-idx');

      if (selected === 'ALL') {
        kpiTotal.textContent = '264.0B';
        kpiFoot.textContent = '-0.9% vs 2022 normalized';
        kpiSched.textContent = '86.9%';
        kpiRecovery.textContent = '100.3%';
      } else {
        const item = regionalData.find(r => r.region === selected);
        if (item) {
          kpiTotal.textContent = `${(item.total2023 / 1000).toFixed(1)}B`;
          kpiFoot.textContent = `${item.cagr} 10-year historical CAGR`;
          kpiSched.textContent = '88.5%';
          kpiRecovery.textContent = `${((item.total2023 / item.total2019) * 100).toFixed(1)}%`;
        }
      }
    });
  }
});
