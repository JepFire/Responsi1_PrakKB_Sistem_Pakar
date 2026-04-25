const avgMoneySlider = document.getElementById('avgMoneySlider');
const avgMoneyInput = document.getElementById('avgMoneyInput');
const streakSlider = document.getElementById('streakSlider');
const streakVal = document.getElementById('streakVal');
const lastResultToggle = document.getElementById('lastResultToggle');
const lastRoundToggle = document.getElementById('lastRoundToggle');
const calcBtn = document.getElementById('calcBtn');

// Sync Money Slider & Input
avgMoneySlider.oninput = () => avgMoneyInput.value = avgMoneySlider.value;
avgMoneyInput.oninput = () => avgMoneySlider.value = avgMoneyInput.value;

// Sync Streak Slider
streakSlider.oninput = () => streakVal.textContent = streakSlider.value;

async function getRecommendation() {
    const data = {
        avg_money: parseFloat(avgMoneyInput.value),
        last_result: lastResultToggle.checked ? "menang" : "kalah",
        is_last_round: lastRoundToggle.checked,
        lose_streak: parseInt(streakSlider.value)
    };

    try {
        const response = await fetch('/api/evaluate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const result = await response.json();
        updateUI(result);
    } catch (err) {
        console.error("Fetch error:", err);
    }
}

function updateUI(res) {
    // Total Points
    const scoreNum = document.getElementById('totalPoints');
    scoreNum.textContent = res.total_points;
    scoreNum.style.color = res.color;
    
    // Decision Badge
    const badge = document.getElementById('decisionBadge');
    const decisionText = document.getElementById('decisionText');
    const recommendationText = document.getElementById('recommendationText');
    const badgeIcon = document.querySelector('.badge-icon');

    decisionText.textContent = res.decision;
    recommendationText.textContent = res.recommendation;
    badge.style.borderColor = res.color;
    
    // Set Icon & Animation
    if (res.decision === "Full Buy") {
        badgeIcon.textContent = "🔥";
        badge.style.background = "rgba(255, 107, 53, 0.05)";
    } else if (res.decision === "Force Buy") {
        badgeIcon.textContent = "⚡";
        badge.style.background = "rgba(240, 180, 41, 0.05)";
    } else {
        badgeIcon.textContent = "🛡️";
        badge.style.background = "rgba(158, 158, 158, 0.05)";
    }

    // Details List
    const detailsList = document.getElementById('detailsList');
    detailsList.innerHTML = '';
    res.details.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        detailsList.appendChild(li);
    });
}

calcBtn.addEventListener('click', getRecommendation);

// Initial Load
getRecommendation();
