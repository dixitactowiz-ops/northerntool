from curl_cffi import requests
import jmespath
import json
import os
import hashlib
import gzip

cookies = {
    'at_check': 'true',
    'dtCookieobejhyz0': 'v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0',
    'BVBRANDID': 'ddfb812b-ce6b-4a2f-b597-b7af2190e44b',
    'AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg': '1',
    'cc_cookie': '%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D',
    'cookie_consent_accepted': 'true',
    'utag_main_vapi_domain': 'northerntool.com',
    '__ogfpid': '30d86eed-e934-470c-ab25-b05815b5e4b1',
    's_cc': 'true',
    '_tt_enable_cookie': '1',
    '_ttp': '01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1',
    '_pin_unauth': 'dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA',
    '_gcl_au': '1.1.322322872.1781679094',
    '_fbp': 'fb.1.1781679094536.892100857478688977',
    '_gid': 'GA1.2.928821069.1781679095',
    '__qca': 'P1-165440bc-d3a7-4c11-9b21-b7051e853905',
    'bluecoreNV': 'true',
    'lo-uid': 'bb203c7c-1781679094266-6aa01a58fbb239a8',
    'SearchHistory': '%7B%22searchItems%22%3A%5B%22air%22%5D%7D',
    'BVImplmain_site': '0394',
    '_alby_user': '6cca8467-a95a-4d22-947f-b7d9e0e8fd02',
    'ftr_ncd': '6',
    'utag_main__sn': '2',
    'utag_main_ses_id': '1781686730685%3Bexp-session',
    'utag_main__ss': '0%3Bexp-session',
    'utag_main_customer_id': '%3Bexp-session',
    'AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg': '179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782291540%7C9%7CMCAAMB-1782291540%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781693940s%7CNONE%7CvVersion%7C5.5.0',
    'page_site_section': 'undefined',
    'mp_northern_tool_mixpanel': 'eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY4Njc2MjM1MSwic2l0ZUNhcnQiOiB7InRvdGFsVmFsdWUiOiA3OTkuOTksIm51bWJlck9mRGlzY291bnRlZFByb2R1Y3RzIjogMCwiZGlzY291bnRJc0FwcGxpZWQiOiBmYWxzZSwibGFzdENhcnRlZEl0ZW0iOiBbCiAgICB7ImlkIjogIjY2NDczIn0KXX19',
    '_uetsid': 'fa2d9a306a1811f19ee7f79d8e937537',
    '_uetvid': 'fa2ded206a1811f1b02b0b0283e6745a',
    'cto_bundle': 'GSpFNl9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDQ1UVdibE43ZzJPMiUyQkJtJTJGeGs4aGxKU0RnUWZWYVdId2d2SXgwSW9zc1M2Z2I5SXl0S1B4RU9hTWlHeDZLazRmV1BGJTJGZ1VWaGFqeXNBMUlWYjVyVUs5WDkwUTAxOW1BRER0bUZOY0RubEYlMkZOaGR6aXBSV0NFZ1hKVG1qdDdXMDhBJTNEJTNE',
    '_rdt_uuid': '1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17',
    '_ga': 'GA1.2.1691627993.1781679095',
    'lo-visits': '6',
    's_sq': 'ntool-dev%3D%2526c.%2526a.%2526activitymap.%2526page%253Dpdp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520grinders%252520%25257C%252520item%2525201540330%2526link%253DProduct%252520Summary%2526region%253Dhotbar-description%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c%2526pid%253Dpdp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520grinders%252520%25257C%252520item%2525201540330%2526pidt%253D1%2526oid%253Dfunctionzr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DDIV',
    'ttcsid': '1781689007205::nK_ILAo13AvpFgfjvf5n.3.1781689073840.0::1.432030.482243::66627.45.474.3326::55323.1698.3140',
    'ttcsid_CKR7SL3C77U0CK802770': '1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781689073840.1',
    '_ga_RE5XGG891L': 'GS2.1.s1781686759$o2$g1$t1781689091$j60$l0$h0',
    'mbox': 'PC#79e9843f4ef045ed9e7089d58f042fda.35_0#1844931948|session#3fc1fddd992f426098c348bbc5c8e28a#1781690963',
    'forterToken': '763a290c5fae412fb4d5f776e6e44b19_1781689100250_16065_UDF9_31ck',
    '_cfuvid': 'Y7h2yvyx_mQaqGByOJ1cXjYHSt0o5QGVvAdQZpx0tp4-1781689116.2344732-1.0.1.1-CV4Y7w5D3y33KTZ2xMWylJ9F8P7U488lQZeefU1war8',
    'cf_clearance': 'r87Ik8A7jtXCN9RdWwmSB0ffjtkPQ2CZuM7dMQDer2o-1781689116-1.2.1.1-TlnfvuJGTIqJJXRZhmJJ7fRMXjnutme87BNmMtcPvyJWvQ8.eTgh9dUZ6Snt2yNqtZoJvFNzSW38_Tve.7Xcqqon5VAjXhwJILTGbVfggAURM6nWujVWZHOg9RZI.bdCQ9U9WkJQkrk8n5qCnEbi4s9FaC8Uh5VDwLSufbFTibMUy4iSh.QvZj7OVTeCKdAv55DfzprvIug05l_aPGfCEJRvwhM5F1_bmLzeLU8bhGKGy0fqVAv0m1iVgmLZRjher.tQV3BlWYbuyPvgS2ED8CSxcv4mADGroauMqTXN2eFwUdAT.t8blF774MnmN_qZs88WZcz0IETWGGOho5mFpMXpUfsTCpagnNjzOiPPvhWZmlwurUfSuJ4qOtvAO.yOrAqrZf7KfFxLUMwCK_.3nLA09su56C05suwIGvs.jerEthtefHnT0DGvGjHpahtD',
    '__cf_bm': 'rbRuFEZSe8NAb7uU1hhjYHfrHInBwYmjwXjBLUdNeec-1781689116.3210766-1.0.1.1-cTGKO9Q54FFOsabZfWV78PtsIwOvrzshtZ5cFwzx.TkEvfGnErcLVt07FIDenGNsMEAuhFcRe1PjTSvGef8C2ZrRkdUUc5GcmfWOifKhNppSRtpMWl_C_a.x6UuHxxg1EFiJBENo094kleClkPDLBw',
    'JSESSIONID': '0000QMJ3dsyrgX0F-WNeJiq0REu:-1',
    'utag_main__pn': '3%3Bexp-session',
    'utag_main__se': '30%3Bexp-session',
    'utag_main__st': '1781690920193%3Bexp-session',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.northerntool.com/products/ingersoll-rand-die-grinder-1-4in-model-3107g-1540330',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version': '"149.0.7827.54"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="149.0.7827.54", "Chromium";v="149.0.7827.54", "Not)A;Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'traceparent': '00-02b401710c41f4c8e04147312a0b8bf7-2a8a810ee821aa0f-01',
    'tracestate': 'fb5e963e-d80b97c5@dtr=1;2a8a810ee821aa0f;1;7d42e83f43a819b7;1781689096190UPPHJKOODHLTNB4OUNT2V3GH51CN00SU;SFGOKSJCRLSOTRVMCMORDHSPFARLTVMA-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'wcpersonalization': '1781686757224-986',
    'wctoken': '10674033%2CmTFADF39h5V%2BAd8ku4mD6IYkTJJE0EaYPO2lUKg2OwzqbUqPIR%2BNPi2hrubuJgzD0fB88iFtgHoKmb%2FIIZEAAyTIxZt%2FPR9a1wBxBrPvj8%2BSuXHSxy2Di6MBPBIwlPDAVLxw4sVumhGEjixDPWa78osOCFGGfndkVyAUHsUFdyPxptUEzbDQnwGXkmrUP5ym1VeRV9pp7542nw5%2FLXatDRulQSczBQNSDVu7lEKJvTYff%2FCgG3rVxHl6DJAaQE4eKDl7qH85OYN5C3HyIYzKLA%3D%3D',
    'wctrustedtoken': '10674033%2CEswdKxYBmdtr8pXiC3zlfaKVPvmJluQEQqh0hsCEgt4%3D',
    'x-dtpc': '4$289096179_932h28vBKQWRCOSPFPVWTQNJHAFSEOPPBPUEHEL-0e0',
    # 'cookie': 'at_check=true; dtCookieobejhyz0=v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0; BVBRANDID=ddfb812b-ce6b-4a2f-b597-b7af2190e44b; AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg=1; cc_cookie=%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D; cookie_consent_accepted=true; utag_main_vapi_domain=northerntool.com; __ogfpid=30d86eed-e934-470c-ab25-b05815b5e4b1; s_cc=true; _tt_enable_cookie=1; _ttp=01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1; _pin_unauth=dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA; _gcl_au=1.1.322322872.1781679094; _fbp=fb.1.1781679094536.892100857478688977; _gid=GA1.2.928821069.1781679095; __qca=P1-165440bc-d3a7-4c11-9b21-b7051e853905; bluecoreNV=true; lo-uid=bb203c7c-1781679094266-6aa01a58fbb239a8; SearchHistory=%7B%22searchItems%22%3A%5B%22air%22%5D%7D; BVImplmain_site=0394; _alby_user=6cca8467-a95a-4d22-947f-b7d9e0e8fd02; ftr_ncd=6; utag_main__sn=2; utag_main_ses_id=1781686730685%3Bexp-session; utag_main__ss=0%3Bexp-session; utag_main_customer_id=%3Bexp-session; AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg=179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782291540%7C9%7CMCAAMB-1782291540%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781693940s%7CNONE%7CvVersion%7C5.5.0; page_site_section=undefined; mp_northern_tool_mixpanel=eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY4Njc2MjM1MSwic2l0ZUNhcnQiOiB7InRvdGFsVmFsdWUiOiA3OTkuOTksIm51bWJlck9mRGlzY291bnRlZFByb2R1Y3RzIjogMCwiZGlzY291bnRJc0FwcGxpZWQiOiBmYWxzZSwibGFzdENhcnRlZEl0ZW0iOiBbCiAgICB7ImlkIjogIjY2NDczIn0KXX19; _uetsid=fa2d9a306a1811f19ee7f79d8e937537; _uetvid=fa2ded206a1811f1b02b0b0283e6745a; cto_bundle=GSpFNl9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDQ1UVdibE43ZzJPMiUyQkJtJTJGeGs4aGxKU0RnUWZWYVdId2d2SXgwSW9zc1M2Z2I5SXl0S1B4RU9hTWlHeDZLazRmV1BGJTJGZ1VWaGFqeXNBMUlWYjVyVUs5WDkwUTAxOW1BRER0bUZOY0RubEYlMkZOaGR6aXBSV0NFZ1hKVG1qdDdXMDhBJTNEJTNE; _rdt_uuid=1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17; _ga=GA1.2.1691627993.1781679095; lo-visits=6; s_sq=ntool-dev%3D%2526c.%2526a.%2526activitymap.%2526page%253Dpdp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520grinders%252520%25257C%252520item%2525201540330%2526link%253DProduct%252520Summary%2526region%253Dhotbar-description%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c%2526pid%253Dpdp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520grinders%252520%25257C%252520item%2525201540330%2526pidt%253D1%2526oid%253Dfunctionzr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DDIV; ttcsid=1781689007205::nK_ILAo13AvpFgfjvf5n.3.1781689073840.0::1.432030.482243::66627.45.474.3326::55323.1698.3140; ttcsid_CKR7SL3C77U0CK802770=1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781689073840.1; _ga_RE5XGG891L=GS2.1.s1781686759$o2$g1$t1781689091$j60$l0$h0; mbox=PC#79e9843f4ef045ed9e7089d58f042fda.35_0#1844931948|session#3fc1fddd992f426098c348bbc5c8e28a#1781690963; forterToken=763a290c5fae412fb4d5f776e6e44b19_1781689100250_16065_UDF9_31ck; _cfuvid=Y7h2yvyx_mQaqGByOJ1cXjYHSt0o5QGVvAdQZpx0tp4-1781689116.2344732-1.0.1.1-CV4Y7w5D3y33KTZ2xMWylJ9F8P7U488lQZeefU1war8; cf_clearance=r87Ik8A7jtXCN9RdWwmSB0ffjtkPQ2CZuM7dMQDer2o-1781689116-1.2.1.1-TlnfvuJGTIqJJXRZhmJJ7fRMXjnutme87BNmMtcPvyJWvQ8.eTgh9dUZ6Snt2yNqtZoJvFNzSW38_Tve.7Xcqqon5VAjXhwJILTGbVfggAURM6nWujVWZHOg9RZI.bdCQ9U9WkJQkrk8n5qCnEbi4s9FaC8Uh5VDwLSufbFTibMUy4iSh.QvZj7OVTeCKdAv55DfzprvIug05l_aPGfCEJRvwhM5F1_bmLzeLU8bhGKGy0fqVAv0m1iVgmLZRjher.tQV3BlWYbuyPvgS2ED8CSxcv4mADGroauMqTXN2eFwUdAT.t8blF774MnmN_qZs88WZcz0IETWGGOho5mFpMXpUfsTCpagnNjzOiPPvhWZmlwurUfSuJ4qOtvAO.yOrAqrZf7KfFxLUMwCK_.3nLA09su56C05suwIGvs.jerEthtefHnT0DGvGjHpahtD; __cf_bm=rbRuFEZSe8NAb7uU1hhjYHfrHInBwYmjwXjBLUdNeec-1781689116.3210766-1.0.1.1-cTGKO9Q54FFOsabZfWV78PtsIwOvrzshtZ5cFwzx.TkEvfGnErcLVt07FIDenGNsMEAuhFcRe1PjTSvGef8C2ZrRkdUUc5GcmfWOifKhNppSRtpMWl_C_a.x6UuHxxg1EFiJBENo094kleClkPDLBw; JSESSIONID=0000QMJ3dsyrgX0F-WNeJiq0REu:-1; utag_main__pn=3%3Bexp-session; utag_main__se=30%3Bexp-session; utag_main__st=1781690920193%3Bexp-session',
}

params = {
    'partNumber': '1540330',
    'storeId': '6970',
    'profileName': 'NTE_V2_findProductByPartNumber_Details',
}

response = requests.get(
    'https://www.northerntool.com/search/resources/api/v2/products',
    params=params,
    cookies=cookies,
    headers=headers,
    impersonate="chrome120"
)

if response.status_code == 200:
    json_data = response.json()

    product_summary = jmespath.search("contents[0].longDescription",json_data)
    Wats_include = jmespath.search("contents[0].auxDescription2",json_data)

    feature_benefits = jmespath.search("contents[0].auxDescription1",json_data)

    item = jmespath.search("contents[0].partNumber",json_data)
    Brand = jmespath.search("contents[0].manufacturer",json_data)

    item = jmespath.search("contents[0]", json_data)
    Manufacturers_Warranty = item.get("url.warranty")
    
    Max_Speed = jmespath.search("contents[0].attributes[15].values[0].value",json_data)
    Air_Inlet_Size = jmespath.search("contents[0].attributes[16].values[0].value",json_data)
    
    print(Manufacturers_Warranty)

    with open("descrip_parser.json", "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

else:
    print(response.status_code)