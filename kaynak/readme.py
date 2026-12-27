import os
H=os.path.dirname(os.path.abspath(__file__)); U='https://github.com/Apof1/'
def pic(n,alt,w): return f'<picture><source media="(prefers-color-scheme: dark)" srcset="img/{n}-dark.svg"><img src="img/{n}-light.svg" alt="{alt}" width="{w}"></picture>'
def card(n,alt,url=None): p=pic(n,alt,'49%'); return f'<a href="{url}">{p}</a>' if url else p
def sec(n,alt,body,op=False): return f'<details{" open" if op else ""}>\n<summary>{pic(n,alt,"96%")}</summary>\n\n{body}\n\n</details>\n'
md=pic('banner','Abdullah Tambaş. Drones, embedded systems, computer vision.','100%')+'''

I build drones and the electronics and software that keep them in the air. Technician at **Eper Technologies**, electronics student at **Ankara University**, certified RC pilot.

'''+sec('sec_flight','Things that fly',card('quadplane','3D printed quadplane')+'\n'+card('teknofest','TEKNOFEST 2024')+'''

- **Quadplane:** the open AWR-721 design, reworked so every part fits a home 3D printer.
- **TEKNOFEST 2024:** a silent-propeller UAV and a high school rocket, two projects in the same season.
- **Teaching:** showed high school students how to design and build a drone from scratch.''',True)+'\n'+sec('sec_vision','Things that see',card('tracker','Target tracker',U+'DusmanGoruldu')+'\n'+card('ipcam','ipcam')+'\n'+card('opencv','OpenCV projects',U+'My-OpenCV-Projects')+'''

- **[Target tracker](https://github.com/Apof1/DusmanGoruldu):** predicts where the target is going and turns two servos toward it. Distance and state show on an LCD.
- **ipcam:** live view, recordings and person detection on a Raspberry Pi 5 with a Hailo-8, plus its own Android app. Clips start 10 seconds before the event.
- **[OpenCV projects](https://github.com/Apof1/My-OpenCV-Projects):** the small experiments it all started from.''')+'\n'+sec('sec_touch','Things you hold',card('passa','PasSA')+'\n'+card('keychains','Keychains',U+'Keychains')+'''

- **PasSA:** the device itself decides who gets in, so it keeps working when the network is down.
- **[Keychains](https://github.com/Apof1/Keychains):** one board, three printed cases: tactical, cat and pastel goth.''')+'\n'+sec('sec_apps','Things you tap',card('gunugelince','Günü Gelince','https://gunugelince.com')+'\n'+card('panom','Panom',U+'Panom-app')+'\n'+card('companion','MCP Companion','https://modrinth.com/mod/mcp-companion')+'\n'+card('burdayim','Burdayım','https://burdayimapp.vercel.app')+'''

- **[Günü Gelince](https://gunugelince.com):** write today, open in 2044. Encrypted in the browser before it is sent. Still in testing. [Code](https://github.com/Apof1/GunuGelince)
- **[Panom](https://github.com/Apof1/Panom-app):** 44 home screen widgets and a pixel cat, built for my own phone.
- **[MCP Companion](https://github.com/Apof1/mcpfabric):** ask in the game chat and it fetches, mines, builds or guards. Fork of MCP Fabric.
- **[Burdayım](https://burdayimapp.vercel.app):** the teacher projects the code, students scan it, names appear at once. A team project: built by Elif Eylül Eryılmaz, Eylül Yağmur Gazelci and Yağmur Akdağ, managed by me.''')+'\n<br>\n\n'+pic('cat','My contributions, with a cat walking on them','100%')+'\n\n'+pic('waka','Coding time this week, from WakaTime','100%')+'\n\n'+pic('tools','Python, C, JavaScript, OpenCV, Arduino, STM32, Raspberry Pi, Jetson, Pixhawk, Fusion 360, SolidWorks, React Native, Linux, Git','100%')+'''

<p align="center"><a href="https://texa.anlayana.com">Website</a> · <a href="https://www.linkedin.com/in/abdullah-tambas/">LinkedIn</a> · <a href="https://instagram.com/abdullah.tambas">Instagram</a></p>
'''
open(os.path.join(H,'..','README.md'),'w',encoding='utf8').write(md)
