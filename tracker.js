body {
  margin: 0;
  font-family: 'Cairo', sans-serif;
  background: linear-gradient(to right, #2a0a3c, #1a1a1a);
  color: #f5f5dc;
}

.dashboard-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px;
}

.title {
  font-size: 42px;
  color: #ffa500;
  margin-bottom: 30px;
  text-shadow: 0 0 12px #ffae42;
}

.box {
  width: 85%;
  max-width: 1000px;
  background: linear-gradient(to bottom right, #2c2c2c, #2a0a3c);
  border: 2px solid #ffa500;
  border-radius: 20px;
  box-shadow: 0 0 25px #ffa500;
  padding: 25px;
  margin-bottom: 30px;
  transition: transform 0.3s ease;
}

.box:hover {
  transform: scale(1.02);
}

.box h2 {
  color: #ffa500;
  margin-bottom: 15px;
  text-shadow: 0 0 8px #ffae42;
}

.badge-grid, .link-grid {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.badge {
  background-color: #3a1a4d;
  color: #ffa500;
  padding: 10px 20px;
  border-radius: 12px;
  box-shadow: 0 0 10px #ffae42;
  font-weight: bold;
  transition: background 0.3s ease;
}

.badge:hover {
  background-color: #4b2b6a;
}

.link-btn {
  background-color: #ffa500;
  color: #2a0a3c;
  padding: 12px 24px;
  border-radius: 12px;
  text-decoration: none;
  font-weight: bold;
  box-shadow: 0 0 10px #ffae42;
  transition: background 0.3s ease;
}

.link-btn:hover {
  background-color: #ffae42;
}