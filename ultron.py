from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <title>ULTRON</title>
      <style>
        body { background: #000; color: #00e5ff; font-family: sans-serif; text-align: center; padding: 20px; }
        h1 { font-size: 32px; letter-spacing: 4px; }
        #chat { background: #111; border: 1px solid #00e5ff; border-radius: 12px; padding: 15px; min-height: 200px; text-align: left; margin: 20px 0; }
        button { background: #00e5ff; color: #000; border: none; padding: 15px 25px; font-size: 18px; border-radius: 50px; font-weight: bold; margin: 5px; }
        input { width: 80%; padding: 12px; border-radius: 20px; border: 1px solid #00e5ff; background: #111; color: white; }
      </style>
    </head>
    <body>
      <h1>ULTRON</h1>
      <p>Voice Online, Sir.</p>
      <div id="chat"><p><b>ULTRON:</b> Hello Sir, I am listening.</p></div>
      <input id="text" placeholder="Type or speak...">
      <br><br>
      <button onclick="sendText()">Send</button>
      <button onclick="listen()">🎤 Speak</button>

      <script>
        function speak(text) {
          let u = new SpeechSynthesisUtterance(text);
          u.rate = 1; u.pitch = 0.8;
          window.speechSynthesis.speak(u);
        }
        function addMsg(who, text) {
          document.getElementById('chat').innerHTML += '<p><b>'+who+':</b> '+text+'</p>';
        }
        function reply(userText) {
          let low = userText.toLowerCase();
          let ans = "Understood, Sir. Processing: " + userText;
          if (low.includes("hello") || low.includes("hi")) ans = "Hello Sir, Ultron online and ready.";
          if (low.includes("deploy")) ans = "Deploying now, Sir. Check your email for confirmation.";
          if (low.includes("status")) ans = "All systems green, Sir. PythonAnywhere is running.";
          if (low.includes("who are you")) ans = "I am Ultron, your personal AI, Sir.";
          addMsg('ULTRON', ans);
          speak(ans);
        }
        function sendText() {
          let t = document.getElementById('text').value;
          if (!t) return;
          addMsg('YOU', t);
          document.getElementById('text').value = '';
          reply(t);
        }
        function listen() {
          let Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
          if (!Rec) { alert("Voice not supported on this browser. Use Chrome on Android."); return; }
          let rec = new Rec();
          rec.lang = 'en-US';
          rec.onresult = function(e) {
            let txt = e.results[0][0].transcript;
            addMsg('YOU (voice)', txt);
            reply(txt);
          };
          rec.start();
          addMsg('ULTRON', 'Listening...');
        }
        speak("Hello Sir, Ultron voice online.");
      </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
    """
