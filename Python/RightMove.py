import requests as rq, bs4, csv, os
from datetime import date, datetime

today = date.today()

def scrape_rightmove(url):
    initial_req_obj = rq.get(url + '0')
    initial_bs4_obj = bs4.BeautifulSoup(initial_req_obj.text, 'html.parser')
    max_page_index = int(initial_bs4_obj.find_all('div','dsrm_dropdown Pagination_pageSelect__dUffQ')[0].find_all('select')[0].find_all('option')[-1].text)
    page_index = 0
    file_path = "RightMove.csv"
    headers = ["Collection Date","Address", "Link", "Date Added", "Price", "Bedrooms", "Bathrooms", "Distance","housetype", "Image Path"]
    img_folder = "RightMove"
    os.makedirs(img_folder, exist_ok=True)
    if os.path.exists(file_path) ==False:
        with open(file_path, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)
    for i in range(1, max_page_index):
        req_obj = rq.get(url + str(page_index))
        bs4_obj = bs4.BeautifulSoup(req_obj.text, 'html.parser')
        property_cards = bs4_obj.find_all('div','PropertyCard_propertyCardContainer__VSRSA')
        counter = 0
        for j in property_cards:
            address = j.find_all('div','PropertyAddress_addressContainer__yZC__')[0].text
            link = 'https://www.rightmove.co.uk' + j.find_all('a', 'propertyCard-link')[0].get('href')

            bedrooms = j.find_all('span', 'PropertyInformation_bedroomsCount___2b5R')[0].text.strip()
            housetype = j.find_all('span', 'PropertyInformation_propertyType__u8e76')[0].text.strip()
            bathrooms = j.find_all('div', 'PropertyInformation_bathContainer__ut8VY')
            bathroom = bathrooms[0].text.strip() if bathrooms else ''
            distance = j.find_all('div', 'StationDistance_stationDistance__yenSq')[0].text.strip()
            dateadded = j.find_all('span', 'MarketedBy_addedOrReduced__Vtc9o')[0].text.strip()
            price = property_cards[1].find_all("div", "PropertyPrice_price__VL65t")[0].text
            img_path = ""
                    #image = j[0].find_all('div','PropertyCardImage_slide__B8bBX PropertyCardImage_propertyImage__HDIrd propertyCard-img')[0].find_all('img')[0].get('src')
            if j.find_all('div','PropertyCardImage_slide__B8bBX PropertyCardImage_propertyImage__HDIrd propertyCard-img') != []:
                img = (j.find_all('div','PropertyCardImage_slide__B8bBX PropertyCardImage_propertyImage__HDIrd propertyCard-img')[0].find_all('img')[0].get('src'))
                img_name = address + '.jpg'
                img_path = os.path.join(img_folder, img_name)
                # Path where the image will be saved
                try:
                    img_response = rq.get(img)
                    with open(img_path, 'wb') as img_file:
                        img_file.write(img_response.content)
                    #print(f"Downloaded image {img_name}")
                except Exception as e:
                    #print(f"Error downloading image {img_name}: {e}")
                    img_path = ""  # If the image download fails, leave the path empty
            rows = [[today,address, link, dateadded, price, bedrooms, bathroom, distance, housetype, img_path]]
            with open(file_path, mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(rows)
            counter += 1
        
        page_index += 24
print(datetime.now())        
scrape_rightmove('https://www.rightmove.co.uk/property-for-sale/find.html?useLocationIdentifier=true&locationIdentifier=POSTCODE%5E1199503&radius=5.0&minPrice=300000&maxPrice=400000&_includeSSTC=on&propertyTypes=detached%2Cbungalow&sortType=2&channel=BUY&transactionType=BUY&displayLocationIdentifier=undefined&tenureTypes=FREEHOLD&index=')
scrape_rightmove('https://www.rightmove.co.uk/property-for-sale/find.html?useLocationIdentifier=true&locationIdentifier=POSTCODE%5E3645516&radius=5.0&minPrice=300000&maxPrice=400000&_includeSSTC=on&propertyTypes=detached%2Cbungalow&sortType=2&channel=BUY&transactionType=BUY&displayLocationIdentifier=undefined&tenureTypes=FREEHOLD&index=')
scrape_rightmove('https://www.rightmove.co.uk/property-for-sale/find.html?useLocationIdentifier=true&locationIdentifier=POSTCODE%5E74367&radius=5.0&minPrice=300000&maxPrice=400000&_includeSSTC=on&propertyTypes=detached%2Cbungalow&sortType=2&channel=BUY&transactionType=BUY&displayLocationIdentifier=undefined&tenureTypes=FREEHOLD&index=')
scrape_rightmove('https://www.rightmove.co.uk/property-for-sale/find.html?useLocationIdentifier=true&locationIdentifier=POSTCODE%5E692134&radius=5.0&minPrice=300000&maxPrice=400000&_includeSSTC=on&propertyTypes=detached%2Cbungalow&sortType=2&channel=BUY&transactionType=BUY&displayLocationIdentifier=undefined&tenureTypes=FREEHOLD&index=0')
print(datetime.now())
