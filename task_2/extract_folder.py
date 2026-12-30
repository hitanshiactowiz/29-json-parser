import os,gzip,json,shutil

def gzip_folder_file(rootpath):
    for dirpath, _, filenames in os.walk(rootpath):
        for filename in filenames:
            if filename.endswith('.json.gz'):
                gz_path = os.path.join(dirpath, filename)
                output_path = gz_path[:-3] 
                
                with gzip.open(gz_path, 'rb') as f_in:
                    data = json.load(f_in)

                with open(output_path, 'w', encoding='utf-8') as f_out:
                    json.dump(data, f_out, indent=4)
                    # with open(output_path, 'wb') as f_out:
                    #     shutil.copyfileobj(f_in, f_out)

                os.remove(gz_path)
                print(f"Extracted: {output_path}")

    return

def load_data():

    new_data = []
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

            path1 = data.get('data',[]).get('cards',[])

            # new_data = []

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

    new_file = f"D:/Python Program/29thDec/task_2/output.json"
    with open(new_file,"w") as file:
        new_data = json.dump(new_dict,file,indent=4)
        file.close()
    

folder_path = "D:/Python Program/29thDec/task_2/PAGESAVE"
gzip_folder_file(folder_path)
load_data()