def LGBTToRGBA(Colour):
    return (Colour[0],(1-(Colour[0]*Colour[2]))*Colour[0]/(2**(1/2))+Colour[1],Colour[2]-(Colour[0]*Colour[2])*(1-Colour[1]),Colour[3])