body {
  margin: 0;
  font-family: 'Cairo', sans-serif;
  background: linear-gradient(to right, #2a0a3c, #1a1a1a);
  color: #f5f5dc;
}

.chatbot-container {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  height: 100vh;
  gap: 60px;
  padding: 40px;
}

.genie-area {
  display: flex;
  justify-content: center;
  align-items: center;
}

.genie-frame {
  background: radial-gradient(circle, #2a0a3c, #000);
  border-radius: 50%;
  padding: 20px;
  box-shadow: 0 0 30px rgba(255, 140, 0, 0.4);
}

.chat-area {
  max-width: 500px;
  text-align: center;
}

.centered-title {
  font-size: 40px;
  margin-bottom: 20px;
  color: #ffae42;
}

.highlight {
  color: #ffa500;
  font-weight: bold;
}

.message-box {
  padding: 30px;
  background: linear-gradient(to bottom right, #2c2c2c, #2a0a3c);
  border: 2px solid #ffa500;
  border-radius: 20px;
  box-shadow: 0 0 25px #ffa500;
  display: flex;
  flex-direction: column;
  align-items: center;
}

#user-input {
  width: 95%;
  padding: 14px;
  font-size: 18px;
  border: none;
  border-radius: 12px;
  margin-bottom: 20px;
  background-color: #2c2c54;
  color: #fff;
  box-shadow: 0 0 12px #ffae42;
}

button {
  padding: 12px 24px;
  font-size: 18px;
  background-color: #ffa500;
  color: #000;
  border: none;
  border-radius: 12px;
  box-shadow: 0 0 12px #ffae42;
  cursor: pointer;
  transition: 0.3s;
}

button:hover {
  background-color: #ffae42;
}

.speech-bubble {
  margin-top: 25px;
  background: #fff8dc;
  color: #333;
  padding: 16px 24px;
  border-radius: 16px;
  font-size: 18px;
  box-shadow: 0 0 15px #ffa500;
  border: 2px solid #ffa500;
  text-align: center;
  max-width: 400px;
}
.hidden {
  display: none;
}