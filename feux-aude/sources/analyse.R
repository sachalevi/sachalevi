# Lancer depuis le dossier contenant jours.csv, avec R de base.
d <- read.csv("jours.csv")
an <- as.integer(substr(d$date,1,4))
stopifnot(nrow(d)==1708, !anyNA(d), !anyDuplicated(d$date), all(table(an)==122))
# Un cumul faible de pluie correspond à une valeur élevée de -pluie.
meteo <- data.frame(T=d$temperature, D=-d$pluie, V=d$vent)
ref <- an <= 2021
test <- an >= 2022 & an <= 2024
test <- test & !(d$date %in% read.csv("lacunes.csv")$date)
y <- d$VIIRS_filtre >= 3
for (q in c(.50,.75,.90)) {
  seuil <- sapply(meteo[ref,],quantile,probs=q,names=FALSE,type=7)
  indicatrices <- 1*sweep(as.matrix(meteo),2,seuil,">")
  score <- rowSums(indicatrices)
  cat("\nQuantile",q,"\n")
  print(seuil)
  print(table(factor(score[test],levels=0:3),y[test]))
  if(q==.50){
    print(table(score[an==2025],y[an==2025]))
    print(table(score[test],d$VIIRS_filtre[test]>=1))
    print(table(indicatrices[test,1],y[test]))
    print(c(moyenne=mean(score[test]),variance=mean((score[test]-mean(score[test]))^2)))
    print(colMeans(indicatrices[test,]))
  }
}
# Colonnes a, b, c et d : les deux, VIIRS seul, MODIS seul, aucun.
accord <- function(x,k) {
  v <- x$VIIRS>=k
  m <- x$MODIS>=k
  u <- sum(v|m)
  c(a=sum(v&m),b=sum(v&!m),c=sum(!v&m),d=sum(!v&!m),
    J=if(u>0) sum(v&m)/u else NA)
}
d0 <- d; d <- d[!d$date %in% read.csv("lacunes.csv")$date,]; an0 <- an; an <- as.integer(substr(d$date,1,4))
annuel <- t(sapply(split(d,an),accord,k=1))
print(annuel)
write.csv(annuel,"accord.csv")
for (k in c(1,3)) print(accord(d,k))
print(accord(d[an==2025,],3))
# Comparaison à critères identiques, toutes classes de confiance.
d <- d0; an <- an0
s <- rowSums(sweep(as.matrix(meteo),2,sapply(meteo[ref,],median),">"))
for (cap in c("VIIRS","MODIS")) print(table(s[test],d[test,cap]>=3))
