import React from 'react'
import "./App.css"
class App extends React.Component{
  render() {
    return(
      <div>
          <h2 id='wel'>Welcome In My Frist Web App</h2>
          <h3>About Me:</h3>
          <p>
            
            My name is Abdelrahman Waleed and i new web developer
            i tried to make a web app.
            i started in coding in 2024 in scratch and i
            tried godot engine but i didn`t settle in it but i found python
            so i learn this i started in python in 2025 in 7/20 
            and i ended it in 2026. i started web developer in 3/1 in 2026.
          </p>

          <h3>My Projects In Python Like:</h3>

          <ul>
            <h4>1:<a href="./text-to-speech.py" download={true}>text to speech</a></h4>
            <h4>2:<a href="./play_sound_0.2.py" download={true}>play_sound</a></h4>
            <h4>3:<a href="./qrcode-app.py" download={true}>qrcode_app</a></h4>
            <h4>4:<a href="./task.py" download={true}>to-do-list app</a></h4>
          </ul>
          <h2>__________________________</h2>

          <h3>My Links:</h3>
          <ul>
            <a href="https://www.youtube.com/@AbdoWaleedMohamed"><h4>Youtube</h4></a>
            <a href="https://www.tiktok.com/@abdelrahmanwaleed305"><h4>TikTok</h4></a>
            <a href="https://www.facebook.com/abdelrahman.waleed.mohamed"><h4>Facebook</h4></a>
          </ul>

      </div>
    )
  }
}

export default App