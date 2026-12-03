p, g = 23, 5
 
raju_private = 6
anitha_private = 15

raju_public = pow(g, raju_private, p)
anitha_public = pow(g, anitha_private, p)
 
# Independently calculated shared secrets
raju_secret = pow(anitha_public, raju_private, p)
anitha_secret = pow(raju_public, anitha_private, p)
 
print("Raju public value:", raju_public)
print("Anitha public value  :", anitha_public)
print("Raju shared key  :", raju_secret)
print("Anitha shared key    :", anitha_secret)
print("Keys match:", raju_secret == anitha_secret)
