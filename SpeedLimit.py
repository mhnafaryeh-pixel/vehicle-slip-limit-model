#the program below observes the weather conditions datas of İzmir and calculates the maximum safe speed for viecheles 
import urllib.request , urllib.error 
from bs4 import BeautifulSoup
import math

def frictionF(temperture,rain,dew):
    if temperture <= 0:
       friction = 0.2
    
    elif rain >= 5:
       friction = 0.4

    elif rain > 0:
       friction = 0.5
    
    elif rain == 0 and temperture <= dew:
       friction = 0.6
    
    elif rain == 0 and temperture > dew:
       friction = 0.8
    
    print(f"The friction is approximatly {friction}")

    return friction

def windF(wind):
    carWeight = 1400
    airDensity = 1.225
    sideArea = 2.5
    c_y = 0.6 
    
    a_wind = (0.5 * airDensity * c_y * sideArea * ((wind/3.6)**2)) / carWeight

    return a_wind

def vF(friction , a_wind):
    g = 9.81

    r_residential = 20
    r_arterial = 60
    r_highway = 250

    v_residental = math.sqrt(r_residential * math.sqrt((friction * g)**2 - a_wind**2))*3.6
    v_arterial = math.sqrt(r_arterial * math.sqrt((friction * g)**2 - a_wind**2))*3.6
    v_highway = math.sqrt(r_highway * math.sqrt((friction * g)**2 - a_wind**2))*3.6

    print(f"Residential streets: {v_residental:.1f} km/h")
    print(f"Arterial roads:      {v_arterial:.1f} km/h")
    print(f"Highways:            {v_highway:.1f} km/h")

url1 = 'https://weather.com/tr-TR/weather/today/l/6f09a75c097b9ae7ccbe29ebdd34812a643dc9447dc37946ad3fbaaeb75245c4'#for degree, wind, dew
url2 = 'https://weather.com/tr-TR/weather/hourbyhour/l/6f09a75c097b9ae7ccbe29ebdd34812a643dc9447dc37946ad3fbaaeb75245c4'#for rain intensity

req = urllib.request.Request(
    url1,
    headers={'User-Agent': 'Mozilla/5.0'}
)
req1 = urllib.request.Request(
    url2,
    headers={'User-Agent': 'Mozilla/5.0'}
)
#above lines are for preventing the browser to block us (most browsers block python)

html = urllib.request.urlopen(req).read()
soup = BeautifulSoup(html, 'html.parser')

html1 = urllib.request.urlopen(req1).read()
soup1 = BeautifulSoup(html1, 'html.parser')

#Lines below are to observe temperture from the web
tagsTemp = soup.find('span', {'data-testid': 'TemperatureValue'})

for span in tagsTemp:
    textTemp = span.text.strip() #in order to convert the tag to list of strings   
    
    if textTemp.isdigit():     #just observing the digits    
        temperture = int(textTemp)
        print(f"The weather is {temperture} degrees")
        break

#lines below are to observe the wind speed
tagsWind = soup.find_all('span')

for span in tagsWind:
    textWind = span.text.strip() #in order to convert the tag to string  
    
    if textWind.isdigit():     #just observing the digits    
        wind = int(textWind)
        print(f"The wind speed is {wind} km/h")
        break

#lines below are to observe the dew point
i = 0
tagsDew = soup.find_all('span', {'data-testid': 'TemperatureValue'})

for span in tagsDew:
    textDew = span.text.strip() #in order to convert the tag to string   
    textD = textDew.split()
    i = i + 1 #Since the html code of the site contains many span, I found the order of the dew point manually which is 7th 
    if i == 7: 
        dewS = textDew
        digit = dewS.find('°')
        dew =int(dewS[0  : digit])
        print(f"The dew point is {dew} degrees")

#lines below are to observe the rain intensity
tagsRain = soup1.find('span', {'data-testid': 'AccumulationValue'})

for span in tagsRain:
        textRain = span.text.strip() #in order to convert the tag to string  
        
        try: #I used try because the rain intensity is always decimal so the isdigit function cannot be used
             rain = float(textRain)
             print(f"The rain intensity is {rain} mm")
        except:
             pass

friction = frictionF(temperture , rain , dew)
a_wind = windF(wind)
v_maxSafe = vF(friction , a_wind)





     
      
        
             
             







        



        

        
        
        

   
    





