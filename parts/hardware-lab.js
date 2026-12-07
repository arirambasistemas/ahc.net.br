/* AHC Hardware Lab — Simulador demonstrativo client-side (ESP32-C6 + MicroPython) */
(function () {
  'use strict';

  var root = document.getElementById('ahc-hardware-lab');
  if (!root) return;

  var reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state = {
    board: 'ESP32-C6',
    firmware: 'MicroPython',
    gpio: 10,
    ledOn: true,
    temperatureC: 29.5,
    running: !reducedMotion,
    telemetryHistory: [29.1, 29.3, 29.4, 29.5, 29.6, 29.5, 29.4, 29.5, 29.7, 29.6, 29.5, 29.5]
  };

  var gpioSelect = document.getElementById('lab-gpio');
  var tempInput = document.getElementById('lab-temp');
  var ledToggleBtn = document.getElementById('lab-led-toggle');
  var runToggleBtn = document.getElementById('lab-run-toggle');
  var ledStateEl = document.getElementById('lab-led-state');
  var ledDotEl = document.getElementById('lab-led-dot');
  var tempOutEl = document.getElementById('lab-temp-value');
  var gpioOutEl = document.getElementById('lab-gpio-value');
  var codeEl = document.getElementById('lab-micropython-code');
  var chartEl = document.getElementById('lab-telemetry-chart');

  function renderCode() {
    if (!codeEl) return;
    codeEl.textContent =
      'from machine import Pin\n' +
      'from time import sleep\n\n' +
      'led = Pin(' + state.gpio + ', Pin.OUT)\n\n' +
      'while True:\n' +
      '    led.value(' + (state.ledOn ? '1' : '0') + ')\n' +
      '    sleep(1)\n' +
      '    led.value(0)\n' +
      '    sleep(1)';
  }

  function renderChart() {
    if (!chartEl) return;
    var bars = state.telemetryHistory.map(function (val) {
      var pct = Math.max(15, Math.min(100, Math.round(((val - 15) / 30) * 100)));
      return '<span style="display:inline-block;width:7%;height:' + pct + '%;background:#F7C85F;margin-right:1%" title="' + val.toFixed(1) + ' °C"></span>';
    }).join('');
    chartEl.innerHTML = bars;
  }

  function render() {
    if (ledStateEl) ledStateEl.textContent = state.ledOn ? 'LIGADO (HIGH)' : 'DESLIGADO (LOW)';
    if (ledDotEl) ledDotEl.classList.toggle('is-on', state.ledOn);
    if (tempOutEl) tempOutEl.textContent = state.temperatureC.toFixed(1) + ' °C (simulado)';
    if (gpioOutEl) gpioOutEl.textContent = 'GPIO ' + state.gpio;
    if (ledToggleBtn) ledToggleBtn.textContent = state.ledOn ? 'Apagar LED virtual' : 'Acender LED virtual';
    if (runToggleBtn) runToggleBtn.textContent = state.running ? 'Pausar demonstração' : 'Iniciar demonstração';
    renderCode();
    renderChart();
  }

  if (gpioSelect) {
    gpioSelect.addEventListener('change', function () {
      state.gpio = parseInt(gpioSelect.value, 10) || 10;
      render();
    });
  }

  if (tempInput) {
    tempInput.addEventListener('input', function () {
      state.temperatureC = parseFloat(tempInput.value) || 29.5;
      state.telemetryHistory.shift();
      state.telemetryHistory.push(state.temperatureC);
      render();
    });
  }

  if (ledToggleBtn) {
    ledToggleBtn.addEventListener('click', function () {
      state.ledOn = !state.ledOn;
      render();
    });
  }

  if (runToggleBtn) {
    runToggleBtn.addEventListener('click', function () {
      state.running = !state.running;
      render();
    });
  }

  setInterval(function () {
    if (!state.running) return;
    state.ledOn = !state.ledOn;
    var delta = (Math.random() - 0.5) * 0.4;
    state.temperatureC = Math.max(15, Math.min(45, Math.round((state.temperatureC + delta) * 10) / 10));
    state.telemetryHistory.shift();
    state.telemetryHistory.push(state.temperatureC);
    if (tempInput) tempInput.value = String(state.temperatureC);
    render();
  }, 1500);

  render();
})();
