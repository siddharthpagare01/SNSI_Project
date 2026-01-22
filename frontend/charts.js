/*
 charts.js
 Common chart utilities for SNSI Project
 Uses Chart.js
*/

let currentChart = null;

// -------------------------------
// USER: SINGLE SNSI BAR CHART
// -------------------------------
function drawUserSNSIChart(canvasId, snsiValue) {

    const ctx = document.getElementById(canvasId).getContext("2d");

    // Destroy old chart if exists
    if (currentChart) {
        currentChart.destroy();
    }

    currentChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: ["SNSI"],
            datasets: [{
                label: "SNSI Score",
                data: [snsiValue],
                backgroundColor: getSNSIColor(snsiValue)
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: "SNSI Value (1–100)"
                    }
                }
            }
        }
    });
}


// -------------------------------
// ADMIN: DISTRICT COMPARISON CHART
// -------------------------------
function drawAdminDistrictChart(canvasId, districts, snsiValues) {

    const ctx = document.getElementById(canvasId).getContext("2d");

    if (currentChart) {
        currentChart.destroy();
    }

    currentChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: districts,
            datasets: [{
                label: "District-wise SNSI",
                data: snsiValues,
                backgroundColor: snsiValues.map(v => getSNSIColor(v))
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: "SNSI Value (1–100)"
                    }
                }
            }
        }
    });
}


// -------------------------------
// COLOR SCALE (MATCHES GIS)
// -------------------------------
function getSNSIColor(snsi) {
    if (snsi <= 20) return "#8B0000";     // Very Poor
    if (snsi <= 40) return "#FF8C00";     // Poor
    if (snsi <= 60) return "#FFD700";     // Moderate
    if (snsi <= 80) return "#7CFC00";     // Good
    return "#006400";                     // Excellent
}
