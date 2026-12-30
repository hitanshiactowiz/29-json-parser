import gzip,json

file_name = f"D:/Python Program/29thDec/440010_3NHJRHCBSM.json.gz"
decompressed_file = f"D:/Python Program/29thDec/compressed_file.json"

def compress_file():
    with gzip.open(file_name, 'rt', encoding='utf-8') as file:
        data = json.load(file)

    with open(decompressed_file, 'w') as f_out:
        new_data = json.dump(data,f_out,indent=4)

    return new_data

def load_data():
    with open(decompressed_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    path1 = data.get('data',[]).get('cards',[])

    new_data = []

    for d in path1:
        a = (d.get('card',{}).get('card',{}).get('gridElements',{}).get('infoWithStyle',{}).get('items',[]))
        for i in a:
            name = i.get('displayName')
            brand = i.get('brand')
            output_detail = {'name': name,'brand': brand}
            # print(output_detail)

        for j in a:
            new_id = (j.get('variations',[]))
            for k in new_id:
                skuid = k.get('skuId')
                spinId = k.get('spinId')
                all_img = k.get('imageIds')
                variations = {'skuId': skuid,'spinId': spinId,"Images": all_img}
                # print(variations)
        
            for media_img in new_id:
                for new_img in media_img.get('medias',[]):
                    old_img = new_img.get('id')
                    media_image = {"Images": old_img}
            # print(media_image)


            for price in new_id:
                mrp = price.get('price').get('mrp').get('units')
                offerPrice = price.get('price').get('offerPrice').get('units')
                discountValue = price.get('price').get('discountValue').get('units')

                price_dict = {
                    'mrp': mrp,
                    'offerPrice': offerPrice,
                    'discountValue': discountValue
                }
            # print(price_dict)

            for subcat in new_id:
                category = subcat.get('subCategoryType')
                # print(category)

            for new_rating in new_id:
                data = new_rating.get('rating',{}) or {}
                new_value = data.get('value',None)
                new_count = data.get('count',None)
                rating = {
                    "value": new_value,
                    "count": new_count
                }
            # print(rating)

            add_data = {
                "Items": output_detail,
                "variations": variations,
                "Media": media_image,
                "price": price_dict,
                "category": category,
                "rating": rating
            }

            new_data.append(add_data)
            # print(new_data)

        new_dict = {"Items": new_data}
        # print(new_dict)
        

    new_file = f"D:/Python Program/29thDec/new_output.json"
    with open(new_file,"w") as file:
        new_data = json.dump(new_dict,file,indent=4)
        file.close()

compress_file()
load_data()