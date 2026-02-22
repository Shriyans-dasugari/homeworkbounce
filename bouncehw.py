import pgzrun
WIDTH = 500
HEIGHT = 500

rectanglex = 200
rectangley = 200
rectanglewidth = 60
rectanglehight = 60
rectanglecolor = 'white'



def draw():
    screen.fill('black')
    rectangle2 = Rect((rectanglex,rectangley),(rectanglewidth,rectanglehight))

    screen.draw.filled_rect(rectangle2,rectanglecolor)

def update():
    global rectanglex,rectangley,rectanglewidth,rectanglehight,rectanglecolor
    if keyboard.left:
        rectanglex-=8
    if keyboard.right:
        rectanglex+=8
    if keyboard.up:
        rectangley-=8
    if keyboard.down:
        rectangley+=8
    
    if rectanglex <20:
            if rectanglex + rectanglewidth < 0:
                rectanglex = WIDTH
                rectanglecolor = 'blue'
            elif rectanglex > WIDTH:
                rectanglex = -rectanglewidth
                rectanglecolor = 'green'

            elif rectangley + rectanglehight < 0:
                rectangley = HEIGHT
                rectanglecolor = 'yellow'

            elif rectangley > HEIGHT:
                rectangley = -rectanglehight
                rectanglecolor = 'pink'

            else:
                rectanglecolor = 'white'
    

    

    


    




pgzrun.go()

