import json
from parsel import Selector
from curl_cffi import requests
import gzip
import hashlib
import re
import random
import math
from urllib.parse import unquote
from concurrent.futures import ThreadPoolExecutor
import os
from rich import print

def fileOperation(data,filename,type,operation):
    filename = filename + "."+type
    if type in ["text","txt","html","py","bat"]:
        if operation in ["w","a","wb"]:
            with open(filename,operation,encoding="utf-8") as f:
                f.write(data)
        elif operation in ["r","rb"]:
            with open(filename,operation,encoding="utf-8") as f:
                return f.read()
    elif type  == "json":
        if operation == "w":
            with open(filename,operation,encoding="utf-8") as f:
                json.dump(data,f,ensure_ascii=False)
        elif operation == "r":
            with open(filename,operation,encoding="utf-8") as f:
                return json.load(f)


def extractJsonDataFromHtml(data,tag,attribute,value):
    try:
        root = Selector(data)
        jsondata = root.xpath(f'//{tag}[contains(@{attribute},"{value}")]').getall()
        final_data =[]
        for each_el in jsondata:
            final_data.append(json.loads((each_el.text_content()).strip()))
        return {
                "is_success" : True,
                "data" : final_data,
                "error" : None

                }
    except Exception as e:
        return {
                "is_success" : False,
                "data" : [],
                "error" : f"Error : {e}"
            }


def getPageDataWithAnyMethod(method,url,pageSavePath,type,params=None,cookies=None,headers=None,json_data=None):
    if not os.path.exists(pageSavePath):
        os.mkdir(pageSavePath)

    os.chdir(pageSavePath)
    filename = encode_data(url,type)
    if os.path.exists(filename):
      data = read_html_direct_gzip(filename)
      return {
                "status": 200,
                "is_success": True,
                "body": data,
                "error": None
            }
    else:
        response = requests.request(method,url, params=params,cookies=cookies,headers=headers,json=json_data, impersonate="chrome120")
        if response.status_code == 200:
            write_html_direct_gzip(response.content,filename)
            return {
                    "status": response.status_code,
                    "is_success": True,
                    "body": response.content,
                    "error": None
                }
        else:
            return {
                    "status": response.status_code,
                    "is_success": False,
                    "body": response.content,
                    "error": "SOMETHING_WENT_WRONG"
                }


def write_html_direct_gzip(html_data, gz_file):
    with gzip.open(gz_file, "wt", encoding="utf-8") as f:
        f.write(html_data)
    return gz_file


def read_html_direct_gzip(gz_file):
    with gzip.open(gz_file, "rt", encoding="utf-8") as f:
        return f.read()


def encode_data(url,type):
    encodedata = url.encode()
    hash_url = hashlib.sha256(encodedata)
    hex_dig = hash_url.hexdigest()
    filename = hex_dig + f".{type}.gz"
    return filename


def getUserAgent():
    list_of_userAgent = (fileOperation(None,"chrome","txt","r")).split("\n")
    return random.choice(list_of_userAgent)


def get_flatten_jmespaths(obj, current_path=""):
    paths = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            safe_key = f'"{key}"' if "-" in key or " " in key else key
            new_path = f"{current_path}.{safe_key}" if current_path else safe_key
            paths.update(get_flatten_jmespaths(value, new_path))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            new_path = f"{current_path}[{i}]"
            paths.update(get_flatten_jmespaths(item, new_path))
    else:
        paths[current_path] = obj
    return paths


def jmespath_to_nested(data):
    result = {}


    for key, value in data.items():
        parts = re.split(r'\.(?![^\[]*\])', key)  # split by dot but ignore inside []


        current = result


        for i, part in enumerate(parts):
            match = re.match(r'([^\[]+)\[(\d+)\]', part)


            if match:
                name, index = match.groups()
                index = int(index)


                if name not in current:
                    current[name] = []


                while len(current[name]) <= index:
                    current[name].append({})


                if i == len(parts) - 1:
                    current[name][index] = value
                else:
                    if not isinstance(current[name][index], dict):
                        current[name][index] = {}
                    current = current[name][index]


            else:
                if i == len(parts) - 1:
                    current[part] = value
                else:
                    if part not in current:
                        current[part] = {}
                    current = current[part]


    return result


def getDetailsFromJson(fname,param,data,querys):
    new_dict = {}
    # print(data)
    path_map = get_flatten_jmespaths(data)
    param_data = get_flatten_jmespaths(param)
    # print(path_map)
    print(param_data)


    for key,value in param_data.items():
        for pk,pv in path_map.items():
            # print(pv,type(pv))
            if str(value) == str(pv):
                print(pv)
                new_dict[key] = pk
                break
    # new_dict = jmespath_to_nested(new_dict)
    new_data =f"""\n\ndef {fname}(apijson):\n\tparams={param}\n"""

    for key,val in new_dict.items():
        new_data = new_data + f"""\tparams["{key.replace('.','"]["')}"] = jmespath.search("{val}",apijson)\n"""


    new_data=new_data+f"""\t{querys}\n\treturn json.loads(response)"""
    # print(new_data)
    return new_data



def run_threads(functionName,listofdata,maxWorker):
    with ThreadPoolExecutor(max_workers=maxWorker) as e:
        e.map(functionName,listofdata)


def GenerateTheBatFile(start,end,terminalcount,command):
   total =  end - (start-1)
   temp = end
   increment = math.ceil(total/terminalcount)
   print(increment)
   batfilestr = '@echo off'
   for i in range(terminalcount):

        if i == 0:
            end = (start-1) + increment
            batfilestr += f'\n\nstart cmd /k "{command} {start} {end}"'
            print(f" start {start},   end {end}")
        elif i == terminalcount -1 :
            batfilestr += f'\nstart cmd /k "{command} {start +1} {temp}"'
            print(f" start {start + 1},   end {temp}")
        else:
            end = start + increment
            batfilestr += f'\nstart cmd /k "{command} {start +1} {end}"'
            print(f" start {start + 1},   end {end}")

        start = end
   batfilestr += '\n\nexit'

   fileOperation(batfilestr,"start","bat","w")

def GenerateTheBatFileForScrapy(start,end,terminalcount,command):
   total =  end - (start-1)
   temp = end
   increment = math.ceil(total/terminalcount)
   batfilestr = '@echo off'
   for i in range(terminalcount):
        end = start + increment
        if i == 0:
            end = (start-1) + increment
            batfilestr += f'\n\nstart cmd /k "{command} -a start_id={start} -a end_id={end}"'
            print(f" start {start},   end {end}")
        elif i == terminalcount -1 :
            batfilestr += f'\nstart cmd /k "{command} -a start_id={start} -a end_id={temp}"'
            print(f" start {start + 1},   end {temp}")
        else:
            end = start + increment
            batfilestr += f'\nstart cmd /k "{command} -a start_id={start +1} -a end_id={end}"'
            print(f" start {start + 1},   end {end}")
        start = end
   batfilestr += '\n\nexit'

   fileOperation(batfilestr,"start","bat","w")


def checkTheDataType(value):
    if isinstance(value,int):
        return "INT"
    elif isinstance(value,str):
        return "VARCHAR(255)"
    elif isinstance(value,float):
        return "DECIMAL(10,2)"
    elif isinstance(value,list):
        return


def create_table_and_functions(tableName,data):

    createtablequerystr=f"""\n\tCREATE TABLE {tableName}(\n\t\tID INT AUTO_INCREMENT PRIMARY KEY,"""
    insertsinglefunctionstr=f"""\n\tINSERT INTO {tableName}("""
    insertsinglefunctionvaluestr=""
    insertsinglefunctionvalues="\t("
    insertmanyfunctionvalues="("
    selectallfunction=f"SELECT * FROM {tableName}"
    selectbyidfunction=f"SELECT * FROM {tableName} WHERE ID BETWEEN %s AND %s"
    selectbyidvalues="(start,end,)"
    updatebyidfunction=f"UPDATE {tableName} SET STATUS = 1 WHERE ID = %s"
    updatebyidvalues="(id,)"




    for key,value in data.items():
        createtablequerystr+=f"""\n\t\t{str(key).upper()} {str(value).upper()},"""
        insertsinglefunctionstr+=f"""\n\t\t{str(key).upper()},"""
        insertsinglefunctionvaluestr+="%s, "
        insertsinglefunctionvalues+=f"""\n\t\tdata.get("{key}"),"""
        insertmanyfunctionvalues+=f"""\n\t\t\titem.get("{key}"),"""



    createtablequerystr+=f"""\n\t\tCREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n\t)"""
    insertsinglefunctionstr+=f"""\n\t)VALUES({insertsinglefunctionvaluestr})"""
    insertsinglefunctionvalues+=f"""\n\t)"""
    insertmanyfunctionvalues+=f"""\n\t\t)"""


    createtablestr=f'''\n\ndef create_table_{tableName}():\n\tconn = get_connection()\n\tcursor = conn.cursor()\n\tquery="""{createtablequerystr}"""\n\tcursor.execute(query)\n\tprint('Table Created Successfully')\n\tcursor.close()\n\tconn.close()'''
    print(createtablestr)
    fileOperation(createtablestr,"db","py","a")

    createinsertfunctionstr=f'''\n\ndef insert_{tableName}(data):\n\tconn = get_connection()\n\tcursor = conn.cursor()\n\tquery="""{insertsinglefunctionstr}"""\n\tvalues={insertsinglefunctionvalues}\n\tcursor.execute(query,values)\n\tprint('Insert data successfully',cursor.lastrowid)\n\tcursor.close()\n\tconn.close()'''
    print(createinsertfunctionstr)
    fileOperation(createinsertfunctionstr,"db","py","a")

    createinsertmanyfunctionstr=f'''\n\ndef insert_many_{tableName}(data):\n\tconn = get_connection()\n\tcursor = conn.cursor()\n\tquery="""{insertsinglefunctionstr}"""\n\tvalues=[]\n\tfor item in data:\n\t\tvalues.append({insertmanyfunctionvalues})\n\tcursor.executemany(query,values)\n\tprint('Insert all data Successfully',cursor.rowcount)\n\tcursor.close()\n\tconn.close()'''
    print(createinsertmanyfunctionstr)
    fileOperation(createinsertmanyfunctionstr,"db","py","a")

    createselectfunctionstr=f'''\n\ndef select_all_{tableName}():\n\tconn = get_connection()\n\tcursor = conn.cursor(dictionary=True)\n\tquery="""{selectallfunction}"""\n\tcursor.execute(query)\n\trows=cursor.fetchall()\n\tprint('Select All Values')\n\tcursor.close()\n\tconn.close()\n\treturn rows'''
    print(createselectfunctionstr)
    fileOperation(createselectfunctionstr,"db","py","a")

    createselectbetweenfunctionstr=f'''\n\ndef select_between_{tableName}(start,end):\n\tconn = get_connection()\n\tcursor = conn.cursor(dictionary=True)\n\tquery="""{selectbyidfunction}"""\n\tcursor.execute(query,{selectbyidvalues})\n\trows=cursor.fetchall()\n\tprint('Select All Values')\n\tcursor.close()\n\tconn.close()\n\treturn rows'''
    print(createselectbetweenfunctionstr)
    fileOperation(createselectbetweenfunctionstr,"db","py","a")

    updatebyid=f'''\n\ndef update_by_id_{tableName}(id):\n\tconn = get_connection()\n\tcursor = conn.cursor()\n\tquery="""{updatebyidfunction}"""\n\tcursor.execute(query,{updatebyidvalues})\n\tprint('updated Value Sucessfully')\n\tcursor.close()\n\tconn.close()'''
    print(updatebyid)
    fileOperation(updatebyid,"db","py","a")

def removeMultipleSpaces(data):
    return " ".join(data.split())