<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Student Tracker</title>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{{ url_for('static', filename='css/tracker.css') }}">
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
  <script src="{{ url_for('static', filename='js/tracker.js') }}" defer></script>
</head>
<body>
  <div class="tracker-container">
    <h1 class="title">Student Tracker</h1>

    <!-- 🎡 Roulette Animation -->
    <div class="roulette-frame">
      <lottie-player
        src="https://assets2.lottiefiles.com/packages/lf20_5ngs2ksb.json"
        background="transparent"
        speed="1"
        style="width: 300px; height: 300px;"
        loop
        autoplay>
      </lottie-player>
    </div>

    <!-- 📊 Progress Graph -->
    <div class="graph-box">
      <canvas id="progressChart"></canvas>
    </div>
  </div>
</body>
</html>