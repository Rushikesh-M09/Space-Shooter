
pygame : ->

.init() : Initialize the PyGame
.QUIT : eans the user clicked X to close your window
.KEYDOWN : Checks if a key is pressed

pygame.image : ->

.load('') : Provide the path of the image to be loaded

pygame.display : ->

.set_mode(w, h) : Creates a window of specified w, h
.set_caption("") : To set the window title
.set_icon(variable) : used to set windo icon stored in a variable
.update() : Updates the screen with every frame

pygame.event : ->

.get() : Poll for events

pygame.mixer : ->

.Sound() : Used to provide in game sound effects
.play() : Used to play the sound file

.mixer.music : ->

.load('') : Used to load a misic file
.play() : Used to play the music file, Play repeatively if provided -1


screen : ->

.fill((RGB)) : Fills the screen with specified color
.blit() : Used to draws objects on the screen

event : ->

.type : Checks if an event is occured by typing
.key : Used to check which key should triger an event
[key such as 'K-A' to 'K_Z'
special keys 'K_SPACE', 'K_LEFT', 'K_RIGHT', 'K_UP', K_DOWN', etc.]

