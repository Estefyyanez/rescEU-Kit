document.addEventListener("DOMContentLoaded", () => {
  // 1. Conmutador de Modo Alto Contraste WCAG con persistencia local
  const contrastBtn = document.getElementById("btn-high-contrast");
  const applyContrast = (enabled) => {
    document.body.classList.toggle("high-contrast", enabled);
    if (contrastBtn) {
      contrastBtn.setAttribute("aria-pressed", String(enabled));
      contrastBtn.textContent = enabled ? "Contraste normal" : "Alto contraste";
    }
  };

  if (localStorage.getItem("resceu_high_contrast") === "1") {
    applyContrast(true);
  }

  if (contrastBtn) {
    contrastBtn.addEventListener("click", () => {
      const nextState = !document.body.classList.contains("high-contrast");
      localStorage.setItem("resceu_high_contrast", nextState ? "1" : "0");
      applyContrast(nextState);
    });
  }

  // 2. Menú responsive en móviles
  const navToggle = document.getElementById("btn-nav-toggle");
  const mainNav = document.getElementById("main-nav");
  if (navToggle && mainNav) {
    navToggle.addEventListener("click", () => {
      const open = mainNav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
  }

  // 3. Actualización interactiva en tiempo real de la Calculadora 72h
  const inputAdultos = document.getElementById("id_adultos");
  const inputNinos = document.getElementById("id_ninos");
  const inputMayores = document.getElementById("id_mayores");
  const livePersonas = document.getElementById("live-personas");
  const liveAgua = document.getElementById("live-agua");
  const liveKcal = document.getElementById("live-kcal");
  const liveFormula = document.getElementById("live-formula");

  if (inputAdultos && inputNinos && inputMayores && liveAgua && liveKcal) {
    const actualizarCalculadora = () => {
      const adultos = Math.max(0, parseInt(inputAdultos.value || "0", 10) || 0);
      const ninos = Math.max(0, parseInt(inputNinos.value || "0", 10) || 0);
      const mayores = Math.max(0, parseInt(inputMayores.value || "0", 10) || 0);
      const total = adultos + ninos + mayores;
      const agua = total * 3 * 3;
      const kcal = total * 2000 * 3;

      if (livePersonas) {
        livePersonas.textContent = `${total} persona(s) · 3 días (72 h)`;
      }
      liveAgua.textContent = `${agua} L`;
      liveKcal.textContent = `${kcal.toLocaleString("es-ES")} kcal`;
      if (liveFormula) {
        liveFormula.textContent =
          `Agua = ${total} × 3 L × 3 días = ${agua} L · ` +
          `Energía = ${total} × 2.000 kcal × 3 días = ${kcal.toLocaleString("es-ES")} kcal`;
      }
    };

    [inputAdultos, inputNinos, inputMayores].forEach((el) => {
      el.addEventListener("input", actualizarCalculadora);
    });
  }

  // 4. Confirmación explícita antes de bloquear stock o activar Alerta Roja
  document.querySelectorAll("[data-confirm]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      const msg = form.getAttribute("data-confirm");
      if (msg && !window.confirm(msg)) {
        event.preventDefault();
      }
    });
  });

  // 5. Test interactivo de preparación familiar (EXTRA 1)
  const quizForm = document.getElementById("form-test-preparacion");
  const quizResult = document.getElementById("resultado-test-preparacion");
  if (quizForm && quizResult) {
    quizForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const checks = Array.from(quizForm.querySelectorAll("input[type='checkbox']"));
      const marcados = checks.filter((c) => c.checked);
      const faltantes = checks.filter((c) => !c.checked).map((c) => c.dataset.label);
      const pct = Math.round((marcados.length / checks.length) * 100);

      let nivel = "Inicial (conviene reforzar suministros básicos)";
      let clase = "alert-error";
      if (pct >= 80) {
        nivel = "Avanzado (buena base orientativa de preparación)";
        clase = "alert-success";
      } else if (pct >= 50) {
        nivel = "Intermedio (faltan algunos elementos clave)";
        clase = "alert-warning";
      }

      const listaFaltantes = faltantes.length
        ? `<p><strong>Te faltaría preparar:</strong> ${faltantes.join(", ")}.</p>`
        : "<p>Has marcado todos los elementos básicos orientativos de esta lista.</p>";

      quizResult.innerHTML = `
        <div class="alert ${clase}" role="status">
          <p><strong>Nivel orientativo: ${pct}% — ${nivel}</strong></p>
          ${listaFaltantes}
          <p class="help-text">Resultado meramente educativo; no constituye una evaluación oficial de seguridad.</p>
        </div>
      `;
    });
  }
});
