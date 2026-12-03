document.addEventListener('DOMContentLoaded', function () {
    const ctx = document.getElementById('myChart');

    if (ctx) {
        const chartType = ctx.dataset.type;
        const unit = ctx.dataset.unit;
        const labels = JSON.parse(ctx.dataset.labels);
        const values = JSON.parse(ctx.dataset.values);

        new Chart(ctx, {
            type: chartType,
            data: {
                labels: labels,
                datasets: [{
                    label: 'Doanh thu (' + unit + ')',
                    data: values,
                    backgroundColor: [
                        'rgba(54, 162, 235, 0.7)',
                        'rgba(255, 99, 132, 0.7)',
                        'rgba(255, 206, 86, 0.7)',
                        'rgba(75, 192, 192, 0.7)',
                        'rgba(153, 102, 255, 0.7)',
                        'rgba(255, 159, 64, 0.7)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                scales: chartType === 'bar' ? {
                    y: { beginAtZero: true }
                } : {}
            }
        });
    }
});