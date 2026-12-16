# Comparer la même liste de dates, avec quatre heures de départ.
f <- read.csv("fenetres.csv")
heures <- t(sapply(split(f,f$heure),function(x){
  v <- x$VIIRS>0
  m <- x$MODIS>0
  c(n=nrow(x), commun=sum(v&m), union=sum(v|m), J=sum(v&m)/sum(v|m))
}))
print(heures)
# Trois médianes de référence propres à chaque territoire
z <- read.csv("territoires.csv")
stopifnot(!anyNA(z))
observations <- lapply(split(z,z$dep),function(x){
  ref <- x$date < "2022-01-01"
  x$score <- (x$temperature>median(x$temperature[ref])) +
    (x$pluie<median(x$pluie[ref])) + (x$vent>median(x$vent[ref]))
  x$positif <- x$pixels>=3
  print(sapply(x[ref,c("temperature","pluie","vent")],median))
  x[!ref,]
})
for(x in observations) print(table(x$score,x$positif))
print(table(do.call(rbind,observations)$score,do.call(rbind,observations)$positif))
# Angström à 13 h locales (11 h UTC en été) deux jours avant la date étudiée
h <- read.csv("horaires.csv")
h$indice <- round(h$U/20+(27-h$T)/10,5)
stopifnot(!anyNA(h),all(table(h$date)==3))
a <- merge(observations[["11"]],aggregate(indice~date,h,median),by="date")
stopifnot(nrow(a)==337)
# À nombre de journées égal, prendre les indices les plus faibles.
for (seuil in 1:3) {
  choix <- a$score>=seuil
  n <- sum(choix)
  limite <- sort(a$indice)[n]
  autre <- a$indice <= limite
  print(c(seuil=seuil,n=n,limite=limite,nAng=sum(autre),
          score=sum(choix & a$positif),Ang=sum(autre & a$positif)))
}
print(a[a$positif,])
write.csv(a,"comparaison.csv",row.names=FALSE)
write.csv(do.call(rbind,observations),"scores.csv",row.names=FALSE)
