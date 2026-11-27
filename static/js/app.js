/**
 * SmartSpend UPeU - Frontend Application Logic
 * Integración con APIs REST de FastAPI, Consumo de API Externa y Visualizaciones con Chart.js
 */

let chartCategorias = null;
let chartPresupuesto = null;
let debounceTimer = null;
let currentTipoCambio = 3.75;
let sugerenciaActualIA = null;
let transaccionesMemoria = [];

document.addEventListener("DOMContentLoaded", () => {
    toggleTipoMovimiento();
    cargarTipoCambio();
    cargarResumen();
    cargarTransacciones();
});

// -----------------------------------------------------------------------------
// 1. TIPO DE CAMBIO EN VIVO (CONSUMO DE API EXTERNA)
// -----------------------------------------------------------------------------
async function cargarTipoCambio() {
    try {
        const res = await fetch("/api/analytics/exchange-rate");
        if (res.ok) {
            const data = await res.json();
            currentTipoCambio = data.tasa_pen;
            document.getElementById("tc-badge").innerText = `1 USD = S/. ${currentTipoCambio.toFixed(2)}`;
            console.log("[SmartSpend] Tipo de cambio cargado:", data);
        }
    } catch (err) {
        console.warn("Error consultando tipo de cambio:", err);
    }
}

// -----------------------------------------------------------------------------
// 2. TOGGLE ENTRE GASTO E INGRESO
// -----------------------------------------------------------------------------
function toggleTipoMovimiento() {
    const radioGasto = document.querySelector('input[name="tipo"][value="Gasto"]');
    const labelGasto = document.getElementById("label-gasto");
    const labelIngreso = document.getElementById("label-ingreso");
    const catContainer = document.getElementById("categoria-container");
    const aiBox = document.getElementById("ai-suggestion-box");

    if (radioGasto.checked) {
        labelGasto.className = "cursor-pointer text-center py-2 rounded-lg font-bold text-xs bg-white text-rose-600 shadow-sm transition";
        labelIngreso.className = "cursor-pointer text-center py-2 rounded-lg font-semibold text-xs text-slate-500 hover:text-slate-700 transition";
        catContainer.style.display = "block";
    } else {
        labelIngreso.className = "cursor-pointer text-center py-2 rounded-lg font-bold text-xs bg-white text-emerald-600 shadow-sm transition";
        labelGasto.className = "cursor-pointer text-center py-2 rounded-lg font-semibold text-xs text-slate-500 hover:text-slate-700 transition";
        catContainer.style.display = "none";
        aiBox.classList.add("hidden");
    }
}

// -----------------------------------------------------------------------------
// 3. AUTO-CATEGORIZACIÓN EN VIVO CON NLP (MODELO 1 ML)
// -----------------------------------------------------------------------------
function predecirCategoriaEnVivo(texto) {
    const radioGasto = document.querySelector('input[name="tipo"][value="Gasto"]');
    if (!radioGasto.checked) return;

    clearTimeout(debounceTimer);
    const box = document.getElementById("ai-suggestion-box");

    if (!texto || texto.trim().length < 3) {
        box.classList.add("hidden");
        return;
    }

    debounceTimer = setTimeout(async () => {
        try {
            const res = await fetch("/api/ml/categorize", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ descripcion: texto.trim() })
            });

            if (res.ok) {
                const data = await res.json();
                sugerenciaActualIA = data.categoria_predicha;
                document.getElementById("ai-cat-name").innerText = data.categoria_predicha;
                document.getElementById("ai-conf-badge").innerText = `${(data.confianza * 100).toFixed(0)}%`;
                box.classList.remove("hidden");
            }
        } catch (err) {
            console.warn("Fallo en categorizador en vivo:", err);
        }
    }, 280);
}

function aplicarSugerenciaIA() {
    if (sugerenciaActualIA) {
        const select = document.getElementById("categoria-input");
        select.value = sugerenciaActualIA;
        document.getElementById("ai-suggestion-box").classList.add("hidden");
    }
}

// -----------------------------------------------------------------------------
// 4. REGISTRAR TRANSACCIÓN (CONSUME FASTAPI POST)
// -----------------------------------------------------------------------------
async function guardarTransaccion(event) {
    event.preventDefault();

    const tipo = document.querySelector('input[name="tipo"]:checked').value;
    const descripcion = document.getElementById("desc-input").value.trim();
    const monto_pen = parseFloat(document.getElementById("monto-input").value);
    const metodo_pago = document.getElementById("metodo-input").value;
    const categoria = tipo === "Gasto" ? document.getElementById("categoria-input").value : "Ingreso";

    const payload = {
        tipo,
        descripcion,
        monto_pen,
        categoria,
        metodo_pago
    };

    try {
        const res = await fetch("/api/transactions/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (res.ok) {
            const data = await res.json();
            
            // Si el modelo marcó anomalía, mostrar alerta didáctica
            if (data.es_anomalia === 1) {
                alert(`⚠️ ¡Alerta de Minería de Datos (Isolation Forest)!\nEl monto registrado (S/. ${monto_pen.toFixed(2)}) fue clasificado como un gasto inusual o atípico para la categoría '${categoria}'.`);
            }

            // Limpiar formulario y recargar
            document.getElementById("desc-input").value = "";
            document.getElementById("monto-input").value = "";
            document.getElementById("ai-suggestion-box").classList.add("hidden");

            cargarResumen();
            cargarTransacciones();
        } else {
            alert("Error al registrar la transacción.");
        }
    } catch (err) {
        console.error("Error guardando transacción:", err);
        alert("Ocurrió un error al contactar al servidor.");
    }
}

// -----------------------------------------------------------------------------
// 5. CARGAR HISTORIAL DE TRANSACCIONES
// -----------------------------------------------------------------------------
async function cargarTransacciones() {
    const filtroTipo = document.getElementById("filtro-tipo").value;
    let url = "/api/transactions/?limit=50";
    if (filtroTipo) url += `&tipo=${filtroTipo}`;

    try {
        const res = await fetch(url);
        if (res.ok) {
            const transacciones = await res.json();
            transaccionesMemoria = transacciones;
            const tbody = document.getElementById("tabla-transacciones-body");
            tbody.innerHTML = "";

            if (transacciones.length === 0) {
                tbody.innerHTML = `<tr><td colspan="7" class="py-6 text-center text-slate-400">No hay transacciones registradas.</td></tr>`;
                return;
            }

            transacciones.forEach(t => {
                const esGasto = t.tipo === "Gasto";
                const colorMonto = esGasto ? "text-rose-600 font-bold" : "text-emerald-600 font-bold";
                const signo = esGasto ? "-" : "+";
                const badgeCat = obtenerBadgeCategoria(t.categoria);
                const anomaliaTag = t.es_anomalia === 1 
                    ? `<span class="bg-rose-100 text-rose-700 text-[10px] px-1.5 py-0.5 rounded font-bold border border-rose-200 badge-anomalia" title="Gasto marcado como anomalía estadística por Isolation Forest">⚠️ Atípico</span>` 
                    : "";

                const fila = `
                    <tr class="hover:bg-slate-50/80 transition">
                        <td class="py-2.5 px-3 text-slate-500 whitespace-nowrap">${t.fecha.substring(0, 10)}</td>
                        <td class="py-2.5 px-3 font-medium text-slate-800">
                            <div class="flex items-center gap-1.5">
                                <span>${t.descripcion}</span>
                                ${anomaliaTag}
                            </div>
                        </td>
                        <td class="py-2.5 px-3">${badgeCat}</td>
                        <td class="py-2.5 px-3 text-slate-600">${t.metodo_pago}</td>
                        <td class="py-2.5 px-3 text-right ${colorMonto} whitespace-nowrap font-mono">
                            ${signo} S/. ${t.monto_pen.toFixed(2)}
                        </td>
                        <td class="py-2.5 px-3 text-right text-slate-400 whitespace-nowrap font-mono">
                            $ ${t.monto_usd.toFixed(2)}
                        </td>
                        <td class="py-2.5 px-3 text-center whitespace-nowrap space-x-1">
                            <button onclick="abrirModalEditar(${t.id})" class="p-1 text-slate-400 hover:text-indigo-600 transition rounded hover:bg-slate-100" title="Editar movimiento">
                                <i data-lucide="edit-3" class="w-3.5 h-3.5 inline"></i>
                            </button>
                            <button onclick="eliminarTransaccion(${t.id})" class="p-1 text-slate-400 hover:text-rose-600 transition rounded hover:bg-slate-100" title="Eliminar movimiento">
                                <i data-lucide="trash-2" class="w-3.5 h-3.5 inline"></i>
                            </button>
                        </td>
                    </tr>
                `;
                tbody.innerHTML += fila;
            });

            lucide.createIcons();
        }
    } catch (err) {
        console.error("Error cargando transacciones:", err);
    }
}

async function eliminarTransaccion(id) {
    if (!confirm(`¿Eliminar la transacción #${id}?`)) return;
    try {
        const res = await fetch(`/api/transactions/${id}`, { method: "DELETE" });
        if (res.ok) {
            cargarResumen();
            cargarTransacciones();
        }
    } catch (err) {
        console.error("Error al eliminar:", err);
    }
}

// -----------------------------------------------------------------------------
// 5.1 MODAL DE EDICIÓN DE TRANSACCIÓN
// -----------------------------------------------------------------------------
function abrirModalEditar(id) {
    const t = transaccionesMemoria.find(item => item.id === id);
    if (!t) return;

    document.getElementById("edit-id").value = t.id;
    document.getElementById("edit-tipo").value = t.tipo;
    document.getElementById("edit-desc").value = t.descripcion;
    document.getElementById("edit-monto").value = t.monto_pen;
    document.getElementById("edit-metodo").value = t.metodo_pago;
    if (t.tipo === "Gasto") {
        document.getElementById("edit-categoria").value = t.categoria;
    }

    toggleTipoEdicion();
    document.getElementById("modal-editar").classList.remove("hidden");
    lucide.createIcons();
}

function cerrarModalEditar() {
    document.getElementById("modal-editar").classList.add("hidden");
}

function toggleTipoEdicion() {
    const tipo = document.getElementById("edit-tipo").value;
    const catContainer = document.getElementById("edit-categoria-container");
    if (tipo === "Ingreso") {
        catContainer.style.display = "none";
    } else {
        catContainer.style.display = "block";
    }
}

async function guardarEdicionTransaccion(event) {
    event.preventDefault();

    const id = document.getElementById("edit-id").value;
    const tipo = document.getElementById("edit-tipo").value;
    const descripcion = document.getElementById("edit-desc").value.trim();
    const monto_pen = parseFloat(document.getElementById("edit-monto").value);
    const metodo_pago = document.getElementById("edit-metodo").value;
    const categoria = tipo === "Gasto" ? document.getElementById("edit-categoria").value : "Ingreso";

    const payload = {
        tipo,
        descripcion,
        monto_pen,
        categoria,
        metodo_pago
    };

    try {
        const res = await fetch(`/api/transactions/${id}`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (res.ok) {
            const data = await res.json();
            if (data.es_anomalia === 1) {
                alert(`⚠️ ¡Alerta de Minería de Datos (Isolation Forest)!\nEl monto actualizado (S/. ${monto_pen.toFixed(2)}) fue detectado como un gasto inusual o atípico.`);
            }
            cerrarModalEditar();
            cargarResumen();
            cargarTransacciones();
        } else {
            alert("Error al actualizar la transacción.");
        }
    } catch (err) {
        console.error("Error al actualizar transacción:", err);
        alert("Ocurrió un error al contactar al servidor.");
    }
}

// -----------------------------------------------------------------------------
// 6. CARGAR RESUMEN GENERAL Y ACTUALIZAR VISUALIZACIONES
// -----------------------------------------------------------------------------
async function cargarResumen() {
    try {
        const res = await fetch("/api/analytics/summary");
        if (res.ok) {
            const data = await res.json();
            const kpis = data.kpis;

            // Actualizar KPIs
            document.getElementById("kpi-balance-pen").innerText = `S/. ${kpis.balance_neto_pen.toFixed(2)}`;
            document.getElementById("kpi-balance-usd").innerText = `$ ${kpis.balance_neto_usd.toFixed(2)} USD`;
            document.getElementById("kpi-ingresos-pen").innerText = `S/. ${kpis.total_ingresos_pen.toFixed(2)}`;
            document.getElementById("kpi-gastos-pen").innerText = `S/. ${kpis.total_gastos_pen.toFixed(2)}`;
            document.getElementById("kpi-hormiga-pen").innerText = `S/. ${kpis.gastos_hormiga_total_pen.toFixed(2)}`;
            document.getElementById("kpi-hormiga-pct").innerText = `${kpis.porcentaje_gastos_hormiga}% del total gastado`;

            // Proyección ML Banner (Modelo 3)
            const proj = data.proyeccion_fin_de_mes;
            actualizarBannerProyeccion(proj);

            // Perfil Financiero (Modelo 4 K-Means)
            const perfil = data.perfil_financiero;
            document.getElementById("perfil-nombre").innerText = perfil.nombre_perfil;
            document.getElementById("perfil-desc").innerText = perfil.descripcion;
            document.getElementById("cluster-tag").innerText = `Cluster #${perfil.cluster_id + 1}`;

            const recsList = document.getElementById("perfil-recs");
            recsList.innerHTML = "";
            perfil.recomendaciones.forEach(rec => {
                recsList.innerHTML += `<li class="flex items-start gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-amber-400 flex-shrink-0 mt-0.5"></i><span>${rec}</span></li>`;
            });

            // Gráficos Chart.js
            renderizarGraficos(data.desglose_categorias);
            lucide.createIcons();
        }
    } catch (err) {
        console.error("Error cargando resumen:", err);
    }
}

function actualizarBannerProyeccion(proj) {
    const banner = document.getElementById("banner-proyeccion");
    const badge = document.getElementById("badge-riesgo");
    const msg = document.getElementById("mensaje-proyeccion");
    const val = document.getElementById("valor-proyectado");
    const icon = document.getElementById("icon-proyeccion");

    val.innerText = `S/. ${proj.balance_proyectado_fin_mes.toFixed(2)}`;
    msg.innerText = proj.mensaje_alerta;

    if (proj.estado_riesgo === "SUPERÁVIT SALUDABLE") {
        banner.className = "p-5 rounded-2xl border border-emerald-200 bg-emerald-50/50 shadow-sm transition-all flex flex-col md:flex-row items-center justify-between gap-4";
        badge.className = "text-xs px-2.5 py-0.5 rounded-full font-bold uppercase tracking-wider bg-emerald-200 text-emerald-800";
        badge.innerText = "Superávit Saludable";
        icon.className = "p-3.5 bg-emerald-100 text-emerald-700 rounded-2xl shadow";
    } else if (proj.estado_riesgo === "ZONA VULNERABLE") {
        banner.className = "p-5 rounded-2xl border border-amber-200 bg-amber-50/50 shadow-sm transition-all flex flex-col md:flex-row items-center justify-between gap-4";
        badge.className = "text-xs px-2.5 py-0.5 rounded-full font-bold uppercase tracking-wider bg-amber-200 text-amber-800";
        badge.innerText = "Zona Vulnerable";
        icon.className = "p-3.5 bg-amber-100 text-amber-700 rounded-2xl shadow";
    } else {
        banner.className = "p-5 rounded-2xl border border-rose-300 bg-rose-50/60 shadow-sm transition-all flex flex-col md:flex-row items-center justify-between gap-4";
        badge.className = "text-xs px-2.5 py-0.5 rounded-full font-bold uppercase tracking-wider bg-rose-200 text-rose-800";
        badge.innerText = "Riesgo de Déficit";
        icon.className = "p-3.5 bg-rose-100 text-rose-700 rounded-2xl shadow";
    }
}

// -----------------------------------------------------------------------------
// 7. RENDERIZACIÓN DE GRÁFICOS CHART.JS
// -----------------------------------------------------------------------------
function renderizarGraficos(categorias) {
    if (!categorias || categorias.length === 0) return;

    const labels = categorias.map(c => c.categoria);
    const montos = categorias.map(c => c.total_pen);
    const presupuestos = categorias.map(c => c.presupuesto_limite);

    const colores = [
        "#4f46e5", "#06b6d4", "#10b981", "#f59e0b",
        "#ef4444", "#8b5cf6", "#ec4899", "#64748b"
    ];

    // Gráfico de Dona: Distribución
    const ctxCat = document.getElementById("chart-categorias").getContext("2d");
    if (chartCategorias) chartCategorias.destroy();

    chartCategorias = new Chart(ctxCat, {
        type: "doughnut",
        data: {
            labels: labels,
            datasets: [{
                data: montos,
                backgroundColor: colores,
                borderWidth: 2,
                borderColor: "#ffffff"
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: "right",
                    labels: { boxWidth: 12, font: { size: 10 } }
                }
            },
            cutout: "68%"
        }
    });

    // Gráfico de Barras: Presupuesto vs Real
    const ctxPres = document.getElementById("chart-presupuesto").getContext("2d");
    if (chartPresupuesto) chartPresupuesto.destroy();

    chartPresupuesto = new Chart(ctxPres, {
        type: "bar",
        data: {
            labels: labels.map(l => l.length > 10 ? l.substring(0, 9) + "..." : l),
            datasets: [
                {
                    label: "Gasto Real (S/.)",
                    data: montos,
                    backgroundColor: "#4f46e5",
                    borderRadius: 4
                },
                {
                    label: "Presupuesto (S/.)",
                    data: presupuestos,
                    backgroundColor: "#cbd5e1",
                    borderRadius: 4
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: "top", labels: { boxWidth: 10, font: { size: 10 } } }
            },
            scales: {
                y: { beginAtZero: true, ticks: { font: { size: 9 } } },
                x: { ticks: { font: { size: 8 } } }
            }
        }
    });
}

function obtenerBadgeCategoria(cat) {
    const badges = {
        "Alimentación": "bg-indigo-50 text-indigo-700 border-indigo-200",
        "Transporte": "bg-cyan-50 text-cyan-700 border-cyan-200",
        "Educación/Materiales": "bg-emerald-50 text-emerald-700 border-emerald-200",
        "Vivienda/Pensión": "bg-purple-50 text-purple-700 border-purple-200",
        "Salud": "bg-rose-50 text-rose-700 border-rose-200",
        "Entretenimiento": "bg-fuchsia-50 text-fuchsia-700 border-fuchsia-200",
        "Gastos Hormiga": "bg-amber-50 text-amber-800 border-amber-300 font-semibold",
        "Servicios/Tecnología": "bg-slate-100 text-slate-700 border-slate-300",
        "Ingreso": "bg-emerald-100 text-emerald-800 border-emerald-300 font-bold"
    };
    const estilo = badges[cat] || "bg-slate-100 text-slate-700 border-slate-200";
    return `<span class="px-2 py-0.5 rounded-md text-[11px] border ${estilo}">${cat}</span>`;
}
