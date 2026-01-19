import math

def calcWiderstandsmoment(mode):
    if mode == 2:
        W = (pow(d, 3) * math.pi) / 16
    else:
        W = (pow(d, 3) * math.pi )/ (32)
    return W

def calcSpannung(M, W):
    return M/W

def calcKerbwirkungAbsatz(mode, printDetails):
    modes = ['Zug/Druck', 'Biegung', 'Torsion']
    modeString = modes[mode]
    AWerte = [0.62, 0.62, 3.4]
    BWerte = [3.5, 5.8, 19]
    CWerte = [0, 0.2, 1]
    zWerte = [0, 3, 2]
    A = AWerte[mode]
    B = BWerte[mode]
    C = CWerte[mode]
    z = zWerte[mode]
    if printDetails == True:
        print('\nKerbwirkung am Absatz für ', modeString)
    alpha = 1 + (1)/(math.sqrt(A * (r/t) + 2 * B * (r/d) * pow(1 + 2 * r / d, 2) + C * pow(r / t, z) * d/D))
    
    if mode == 1 or mode == 0:
        phi = 1/ (math.sqrt((8 * (D - d))/(r)) + 2)
        
        G = (2.3 / r) * (1 + phi)
    elif mode == 2:
        G = 1.15 / r
        phi = 0
    
    n = 1 + math.sqrt(G) * pow(10, -0.7)
    
    betaKB = alpha / n
    
    sigmaB = calcSpannung(M, calcWiderstandsmoment(mode))
    sigmaKB = betaKB * sigmaB
    if printDetails == True:
        print('alpha: ', alpha, '\tphi: ', phi, 'G\': ', G, '\tn: ', n, '\tbetaKB: ', betaKB, '\tsigmaB: ', sigmaB, '\tsigmaKB: ', sigmaKB)
    return sigmaKB

def calcKerbwirkungNut(mode, D, d, s):
    modes = ['Zug/Druck', 'Biegung', 'Torsion']
    modeString = modes[mode]
    AWerte = [1.27, 1.17, 0]
    BWerte = [3.5, 1.08, 0]
    A = AWerte[mode]
    B = BWerte[mode]
    #print('\nKerbwirkung an der Nut für ', modeString)
    rNut = s * 0.1
    q = pow(10, -1 * (0.514 + (0.00152 * Rp)))
    if mode == 2:
        rf = rNut + q
        beta = 1.48 + (0.45 * math.sqrt((D - d) / (2 * rf)))
        if beta >= 4:
            beta = 4
        #print('beta: ', beta)
        sigma = calcSpannung(M, (calcWiderstandsmoment(mode)))
        sigmakb = sigma * beta
        #print('Überhöhte Spannung in ', modeString, ' = ', sigmakb)
        return sigmakb
    else:
        rf = rNut + (2.9 * q)
        beta = 0.9 * (A + (B * math.sqrt((D - d) / (2 * rf))))
        if beta >= 2.5:
            beta = 2.5
        #print('beta: ', beta)
        sigma = calcSpannung(M, (calcWiderstandsmoment(mode)))
        sigmakb = sigma * beta
        #print('Überhöhte Spannung in ', modeString, ' = ', sigmakb)
        return sigmakb
    
def calcBiegemoment():
    Mb = Frad2 * ((pow(lz, 2)/6) + (0.5 * ((lz * la) + pow(la, 2))))
    #print('Summe Biegemoment: ', Mb)
    return Mb


def selectDia(D):
    for dia in outDias:
        if dia >= D:
            return dia
        

####################################################################################################################################
#Materialeigenschaften
Rp = 850            #Dehngrenze
sigmaBW = 600       #Biegewechselfestigkeit

#Zahnfußspannung
sigmaFlim = 860     #Zahnfußdauerfestigkeit
SZ = 1.3            #Sicherheitsfaktor für die Zahnfußspannung
facFP = 0.8         #Faktor für die zulässige Zahnfußspannung, typ. 0.8 - 0.9
facF = 1.3          #Faktor für die auftretende Zahnfußspannung, typ. 1.0 - 1.3

#Zahnflankenpressung
sigmaHlim = 1500    #Zahnflankendauerfestigkeit
SH = 1.2            #Sicherheitsfaktor Flankenpressung
E = 210000          #E-Modul
v = 0.3            #Poisson-Zahl
facHP = 0.9         #Faktor für die Zulässige Zahnflankenpressung, typ. 0.8 - 0.9
facH = 1.2          #Faktor für die auftretende Zahnflankenpressung, typ. 1.0 - 1.3

#Kräfte
T = 350000          #Drehmoment in N*mm
Fu = 9722.22        #Umfangskraft, bei beiden Rädern gleich
Frad = 2888.88      #Radialkraft, bei beiden Rädern gleich
Fax = 1944.44       #Axialkraft, bei beiden Rädern gleich

#Maße der Welle
la = 10             #Länge des Wellenabsatzes neben der Verzahnung
sFW = 3             #Sicherheitsfaktor Biegespannung, typ. 3-5

#Nut berechnen?
nut = False         #True: Welle wird mit belasteter Nut ausgelegt;  False: Welle wird ohne belastete Nut ausgelegt

showDetails = True #True: zeige Bewertungen für jede versuchte Kombination von d und D
numSolutions = 11   #Anzahl der gefundenen Lösungen die gezeigt werden sollen
######################################################################################################################################

#Programmcode

#Nutdaten aus Tabellenbuch
outDias = [10, 12, 15, 17, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 75, 80, 90, 100, 105, 110, 120, 130]
inDiasNut = {10: 9.6, 12:11.5, 15: 14.3, 17: 16.2, 20: 19, 25: 23.9, 30: 28.6, 35: 33, 40: 37.5, 45: 42.5, 50: 47, 60: 57, 65: 62, 70: 67, 75: 72, 80: 76.5, 90: 86.5, 100: 96.5, 105: 101, 110: 106, 120: 116, 130: 126}
sDiasNut = {10: 1, 12: 1, 15: 1, 17: 1, 20: 1.2, 25: 1.2, 30: 1.5, 35: 1.5, 40: 1.75, 45: 1.75, 50: 2, 60: 2, 65: 2.5, 70: 2.5, 75: 2.5, 80: 2.5, 90: 3, 100: 3, 105: 4, 110: 4, 120: 4, 130: 4}

Frad2 = math.sqrt(pow(Frad, 2) + pow(Fu, 2)) * 0.5 / 4  #kombinierte Radialkraft, aus Fu und Frad, pro Lage (geteilt durch 4)
mn = 4.5
sigmaFP = facFP * sigmaFlim
sigmaF = sigmaFP/SZ
bs = facF * Fu / (sigmaF * mn)
sigmaHP = facHP * sigmaHlim
sigmaH = sigmaHP/SH
ph = sigmaH/facH
alphaH = 20
rc = 8.38
Ee = E / (1 - pow(v, 2))
FN = Fu / math.cos(2 * math.pi * alphaH / 360)
bh = ((FN * Ee) / (math.pi * 2 * rc * pow(ph, 2)))

if bs >= bh:
    bz = bs
else:
    bz = bh
lz = bz * 0.5
sigmaBZul = sigmaBW / sFW
diaMin = 2.17 * (pow((T * 2) / sigmaBZul, 1/3))
d = int(diaMin + 1)
D = d + 5
print('\nminimaler Wellendurchmesser:\t\t', diaMin)
sigmaZmin = calcSpannung(Fax, calcWiderstandsmoment(0))
print('maximale Zugspannung für diaMin:\t', sigmaZmin)
sigmaBmin = calcSpannung(calcBiegemoment(), calcWiderstandsmoment(1))
print('maximale Biegespannung für diaMin:\t', sigmaBmin)
sigmaTmin = calcSpannung(T, calcWiderstandsmoment(2))
print('maximale Torsionsspannung für diaMin:\t', sigmaTmin)
counter = 1
solutions = list()
while len(solutions) < numSolutions:
    if nut == True:
        d = selectDia(d)
        dNut = inDiasNut[d]
        sNut = sDiasNut[d]
    print('\n\nIteration ', counter, 'D: ', D, '\td: ', d, '----------------------------------------------------------------')
    r = 1
    t = (D - d) * 0.5
    #print('gewählter Wellendurchmesser: ', D)
    #print('gewählter Absatzdurchmesser: ', d)
    #print('gewählter Nutdurchmesser: ', dNut)
    #print('gewählte Nutbreite: ', sNut)
    #Absatz
    #Zug
    M = Fax
    mode = 0
    sigmaAZ = calcKerbwirkungAbsatz(mode, False)
    if sigmaAZ <= sigmaZmin:
        AZ = True
    #    print('AZ passed')
    else:
        AZ = False
    #    print('AZ failed')
    #Biegung
    M = calcBiegemoment()
    mode = 1
    sigmaAB = calcKerbwirkungAbsatz(mode, False)
    if sigmaAB <= sigmaBmin:
        AB = True
    #    print('AB passed')
    else:
        AB = False
    #    print('AB failed')
    #Torsion
    M = T
    mode = 2
    sigmaAT = calcKerbwirkungAbsatz(mode, False)
    if sigmaAT <= sigmaTmin:
        AT = True
    #    print('AT passed')
    else:
        AT = False
    #    print('AT failed')
    if nut == True:
        #Nut
        #
        #Zug
        M = Fax
        mode = 0
        sigmaNZ = calcKerbwirkungNut(mode, D, d, sNut)
        if sigmaNZ <= sigmaZmin:
            NZ = True
    #        print('NZ passed')
        else:
            NZ = False
    #        print('NZ failed')
        #Biegung
        M = calcBiegemoment()
        mode = 1
        sigmaNB = calcKerbwirkungNut(mode, D, d, sNut)
        if sigmaNB <= sigmaBmin:
            NB = True
    #        print('NB passed')
        else:
            NB = False
    #        print('NB failed')
        #Torsion
        M = T
        mode = 2
        sigmaNT = calcKerbwirkungNut(mode, D, d, sNut)
        if sigmaNT <= sigmaTmin:
            NT = True
    #        print('NT passed')
        else:
            NT = False
    #        print('NT failed')
    else:
        NZ = True
        NB = True
        NT = True    
    #Beenden oder iterieren
    if showDetails == True:
        print('D: ', D, '\td: ', d, 'AZ: ', AZ, '\tAB: ', AB, '\tAT: ', AT, '\tNZ: ', NZ, '\tNB: ', NB, 'NT: ', NT)  
     
    if AZ and AB and AT and NZ and NB and NT:
        solutions.append((d, D))
        calcKerbwirkungAbsatz(0, True)
        calcKerbwirkungAbsatz(1, True)
        calcKerbwirkungAbsatz(2, True)
    if D > d + (d * 0.1):
        D = D - 1
    else:
        if d % 5 == 0:
            d = d + 5
        else:
            d = d + 1
        D = d + 10
    counter = counter + 1
print('\nZahnbreite:\nnach Fußspannung:\t', bs, '\nnach Pressung:\t\t', bh)
print('\nLösungen:')
for i in solutions:
    print('Absatzdurchmesser: ', i[0], '\t\tWellendurchmesser: ', i[1])
