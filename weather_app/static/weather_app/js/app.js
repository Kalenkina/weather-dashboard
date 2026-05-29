document.addEventListener("DOMContentLoaded", () => {

    let currentCity = "Almaty";

    let meteogramChart = null;
    let aqiChart = null;

    async function loadDashboard(city) {
        try {
            const res = await fetch(`/api/dashboard-data/?city=${city}`);
            const data = await res.json();

            console.log("Dashboard data:", data);

            renderCurrent(data.current);
            renderHourly(data.hourly_forecast);
            renderWeekly(data.weekly_forecast);
            renderMeteogram(data.meteogram);
            renderAQI(data.aqi_chart);

        } catch (error) {
            console.error("Error loading dashboard:", error);
        }
    }

    function renderCurrent(current) {
        if (!current) return;

        document.getElementById("temp").innerText =
            current.temperature !== null ? `${current.temperature}°C` : "--°C";

        document.getElementById("wind").innerText =
            `Скорость ветра: ${current.wind_speed ?? "--"} km/h`;

        document.getElementById("humidity").innerText =
            `${current.humidity ?? "--"}%`;

        document.getElementById("cloudiness").innerText =
            `${current.cloudiness ?? "--"}%`;

        document.getElementById("pressure").innerText =
            `${current.pressure ?? "--"} hPa`;
    }

    function renderHourly(data) {
        const container = document.getElementById("hourly");
        if (!container || !data) return;

        container.innerHTML = "";

        data.forEach(item => {
            container.innerHTML += `
                <div class="hour-card">
                    <div>${item.time}</div>
                    <div>${item.icon}</div>
                    <div>${item.temp}°C</div>
                </div>
            `;
        });
    }

    function renderWeekly(data) {
        const container = document.getElementById("weekly");
        if (!container || !data) return;

        container.innerHTML = "";

        data.forEach(item => {
            container.innerHTML += `
                <div class="forecast-card">
                    <div>${item.day}</div>
                    <div>${item.icon}</div>
                    <div>${item.temp}°C</div>
                </div>
            `;
        });
    }

    function renderMeteogram(data) {

    const ctx = document.getElementById("meteogramChart");

    if (!ctx || !data) return;

    if (meteogramChart) {
        meteogramChart.destroy();
    }

    meteogramChart = new Chart(ctx, {

        type: "line",

        data: {
            labels: data.labels,

            datasets: [
                {
                    label: "Температура",
                    data: data.temperature,
                    tension: 0.4
                },

                {
                    label: "Влажность",
                    data: data.humidity,
                    tension: 0.4
                },

                {
                    label: "Порыв ветра",
                    data: data.wind_gust,
                    tension: 0.4
                },

                {
                    label: "Осадки",
                    data: data.rain,
                    type: "bar"
                }
            ]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

function renderAQI(data) {

    const ctx = document.getElementById("aqiChart");

    if (!ctx || !data) return;

    if (aqiChart) {
        aqiChart.destroy();
    }

    aqiChart = new Chart(ctx, {

        type: "bar",

        data: {
            labels: data.labels,

            datasets: [{
                label: "AQI",
                data: data.values
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });
}

    const citySelect = document.getElementById("citySelect");

    if (citySelect) {
        citySelect.addEventListener("change", (e) => {
            currentCity = e.target.value;
            loadDashboard(currentCity);
        });
    }

    setInterval(() => {
        loadDashboard(currentCity);
    }, 300000);

    loadDashboard(currentCity);
});

  const hour = new Date().getHours();
  const body = document.body;

  if(hour >= 6 && hour < 17){
    body.style.background = `
      linear-gradient(
        to bottom,
        #bfe4ff,
        #dbefff,
        #f4f7ff
      )
    `;
  }
  else if(hour >= 17 && hour < 21){
    body.style.background = `
      linear-gradient(
        to bottom,
        #4b5d7a,
        #6d7f99,
        #a2b0c5
      )
    `;
  }
  else{
    body.style.background = `
      linear-gradient(
        to bottom,
        #0f172a,
        #1e293b,
        #334155
      )
    `;

    body.style.color = "";
  }