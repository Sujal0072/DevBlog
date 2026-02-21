<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Simple Bike Racing Game</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      background: #111;
      display: flex;
      align-items: center;
      justify-content: center;
      height: 100vh;
      font-family: Arial, sans-serif;
      color: #fff;
    }

    #gameContainer {
      position: relative;
    }

    canvas {
      background: #333;
      display: block;
      border: 4px solid #fff;
    }

    #score {
      position: absolute;
      top: 8px;
      left: 8px;
      font-size: 18px;
      color: #fff;
      text-shadow: 1px 1px 2px #000;
    }

    #gameOver {
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-direction: column;
      background: rgba(0, 0, 0, 0.6);
      color: #fff;
      font-size: 24px;
      visibility: hidden;
    }

    #gameOver button {
      margin-top: 12px;
      padding: 8px 16px;
      font-size: 18px;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <div id="gameContainer">
    <canvas id="gameCanvas" width="400" height="600"></canvas>
    <div id="score">Score: 0</div>
    <div id="gameOver">
      <div>Game Over</div>
      <button id="restartBtn">Restart</button>
    </div>
  </div>

  <script>
    const canvas = document.getElementById('gameCanvas');
    const ctx = canvas.getContext('2d');

    const scoreEl = document.getElementById('score');
    const gameOverEl = document.getElementById('gameOver');
    const restartBtn = document.getElementById('restartBtn');

    const roadWidth = 260;
    const laneCount = 3;
    const laneWidth = roadWidth / laneCount;
    const roadX = (canvas.width - roadWidth) / 2;

    const player = {
      x: roadX + laneWidth / 2,
      y: canvas.height - 100,
      width: 30,
      height: 60,
      speed: 6,
      lane: 1 // 0,1,2
    };

    let obstacles = [];
    let keys = {};
    let gameRunning = true;
    let lastTime = 0;
    let spawnTimer = 0;
    let spawnInterval = 1200; // ms
    let score = 0;

    window.addEventListener('keydown', (e) => {
      keys[e.key] = true;
    });

    window.addEventListener('keyup', (e) => {
      keys[e.key] = false;
    });

    restartBtn.addEventListener('click', () => {
      resetGame();
    });

    function resetGame() {
      obstacles = [];
      gameRunning = true;
      score = 0;
      scoreEl.textContent = 'Score: 0';
      spawnTimer = 0;
      lastTime = 0;
      player.lane = 1;
      player.x = roadX + laneWidth / 2;
      gameOverEl.style.visibility = 'hidden';
      requestAnimationFrame(gameLoop);
    }

    function spawnObstacle() {
      const lane = Math.floor(Math.random() * laneCount);
      const bikeWidth = 30;
      const bikeHeight = 60;

      const x = roadX + laneWidth * lane + laneWidth / 2;
      obstacles.push({
        x,
        y: -bikeHeight,
        width: bikeWidth,
        height: bikeHeight,
        speed: 4 + Math.random() * 2
      });
    }

    function update(dt) {
      if (!gameRunning) return;

      if ((keys['ArrowLeft'] || keys['a'] || keys['A']) && player.lane > 0) {
        player.lane -= 1;
        keys['ArrowLeft'] = keys['a'] = keys['A'] = false;
      }
      if ((keys['ArrowRight'] || keys['d'] || keys['D']) && player.lane < laneCount - 1) {
        player.lane += 1;
        keys['ArrowRight'] = keys['d'] = keys['D'] = false;
      }

      player.x = roadX + laneWidth * player.lane + laneWidth / 2;

      spawnTimer += dt;
      if (spawnTimer > spawnInterval) {
        spawnObstacle();
        spawnTimer = 0;
        if (spawnInterval > 500) spawnInterval -= 20;
      }

      obstacles.forEach((o) => {
        o.y += o.speed;
      });

      obstacles = obstacles.filter((o) => o.y < canvas.height + o.height);

      for (let o of obstacles) {
        if (rectsCollide(player, o)) {
          gameRunning = false;
          gameOverEl.style.visibility = 'visible';
          break;
        }
      }

      score += dt * 0.01;
      scoreEl.textContent = 'Score: ' + Math.floor(score);
    }

    function rectsCollide(a, b) {
      return !(
        a.x - a.width / 2 > b.x + b.width / 2 ||
        a.x + a.width / 2 < b.x - b.width / 2 ||
        a.y - a.height / 2 > b.y + b.height / 2 ||
        a.y + a.height / 2 < b.y - b.height / 2
      );
    }

    function drawRoad() {
      ctx.fillStyle = '#555';
      ctx.fillRect(roadX, 0, roadWidth, canvas.height);

      ctx.strokeStyle = '#fff';
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(roadX, 0);
      ctx.lineTo(roadX, canvas.height);
      ctx.moveTo(roadX + roadWidth, 0);
      ctx.lineTo(roadX + roadWidth, canvas.height);
      ctx.stroke();

      ctx.strokeStyle = '#ddd';
      ctx.setLineDash([20, 20]);
      ctx.lineWidth = 2;
      for (let i = 1; i < laneCount; i++) {
        const x = roadX + laneWidth * i;
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, canvas.height);
        ctx.stroke();
      }
      ctx.setLineDash([]);
    }

    function drawBike(bike, color) {
      ctx.save();
      ctx.translate(bike.x, bike.y);
      ctx.fillStyle = color;
      ctx.fillRect(-bike.width / 2, -bike.height / 2, bike.width, bike.height);
      ctx.fillStyle = '#000';
      ctx.fillRect(-bike.width / 2 + 4, -bike.height / 2 + 10, bike.width - 8, 8);
      ctx.fillRect(-bike.width / 2 + 4, bike.height / 2 - 18, bike.width - 8, 8);
      ctx.restore();
    }

    function draw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      drawRoad();

      drawBike(player, '#0f0');

      obstacles.forEach((o) => {
        drawBike(o, '#f00');
      });
    }

    function gameLoop(timestamp) {
      if (!lastTime) lastTime = timestamp;
      const dt = timestamp - lastTime;
      lastTime = timestamp;

      update(dt);
      draw();

      if (gameRunning) {
        requestAnimationFrame(gameLoop);
      }
    }

    requestAnimationFrame(gameLoop);
  </script>
</body>
</html>