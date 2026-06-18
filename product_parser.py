from curl_cffi import requests
import jmespath
import json
import os
import hashlib
import gzip



cookies = {
    'at_check': 'true',
    'mboxEdgeCluster': '41',
    'dtCookieobejhyz0': 'v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0',
    'BVBRANDID': 'ddfb812b-ce6b-4a2f-b597-b7af2190e44b',
    'AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg': '1',
    'AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg': '179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782283889%7C12%7CMCAAMB-1782283889%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781686289s%7CNONE%7CvVersion%7C5.5.0',
    'cc_cookie': '%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D',
    'utag_main__sn': '1',
    'utag_main_ses_id': '1781679091863%3Bexp-session',
    'cookie_consent_accepted': 'true',
    'utag_main_vapi_domain': 'northerntool.com',
    '__ogfpid': '30d86eed-e934-470c-ab25-b05815b5e4b1',
    'utag_main_customer_id': '%3Bexp-session',
    's_cc': 'true',
    'utag_main__ss': '0%3Bexp-session',
    '_tt_enable_cookie': '1',
    '_ttp': '01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1',
    '_pin_unauth': 'dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA',
    '_gcl_au': '1.1.322322872.1781679094',
    '_fbp': 'fb.1.1781679094536.892100857478688977',
    '_gid': 'GA1.2.928821069.1781679095',
    '__qca': 'P1-165440bc-d3a7-4c11-9b21-b7051e853905',
    'bluecoreNV': 'true',
    'lo-uid': 'bb203c7c-1781679094266-6aa01a58fbb239a8',
    'lo-visits': '1',
    'SearchHistory': '%7B%22searchItems%22%3A%5B%22air%22%5D%7D',
    'BVImplmain_site': '0394',
    '_alby_user': '6cca8467-a95a-4d22-947f-b7d9e0e8fd02',
    '_cfuvid': 'FIuBf3mdTIk39W2Ar6GJgQB258GJrp8uBMmAQy8ARts-1781683156.7083657-1.0.1.1-hKtTdyvbwiygqotkMjPum2sdz7M50KnfnjGQ7qL3Y6E',
    '_ga': 'GA1.2.1691627993.1781679095',
    'cto_bundle': 'UD_TAF9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDRRQkdOdHk0NnB3c28lMkJKWWF0alhlck9Mc3RPVVVMTVJPRlVjVG4wVms5MzBYR3FycUFwWlBxQ3U5RGYlMkIlMkJFVGRQRUVjSnRNZGxBOUtuSEg0MlU2cUslMkI5VzBFWDdzR2cwMWRTY3pIU2xQRm96T2dkUmV2VlFCQ1ZXemRVJTJGY1U2eEElM0QlM0Q',
    '_rdt_uuid': '1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17',
    '_uetsid': 'fa2d9a306a1811f19ee7f79d8e937537',
    '_uetvid': 'fa2ded206a1811f1b02b0b0283e6745a',
    'page_site_section': 'undefined',
    'ttcsid': '1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781683839820.0::1.3678879.3247055::4746517.27.488.1984::4702526.1961.1678',
    'ttcsid_CKR7SL3C77U0CK802770': '1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781683839820.1',
    's_sq': '%5B%5BB%5D%5D',
    '_ga_RE5XGG891L': 'GS2.1.s1781679094$o1$g1$t1781683926$j60$l0$h0',
    'utag_main__pn': '12%3Bexp-session',
    'utag_main__se': '100%3Bexp-session',
    'utag_main__st': '1781685752577%3Bexp-session',
    'cf_clearance': '2Jfnpx770IY1aKTVj22TwyAHImRo5Ncqu4ZgvC.39Fo-1781683952-1.2.1.1-f24SbPnaGQgxKDLc.h0QeS04_T2XgE6JS.0ZOgs1sr.Dedc0GT93_iBAoqQnm2kH29lbGQBl0.UgJRJa6l2HGfXgw_tf6GLCir2pUA73TTInVKoM52uLCjHcuqY4Obd2zH28b7voqNXxaH1UELxRBJbczW6LYjLiHjWfjrCzSS_1xPi3FJXZW8ZWH5QtqDRoFlgfMM7SpBLCWPPratUQYzsmvAhX6dX9sdkON1hwCBySj6XSPS8fIOAV8_3GILyGn8mTICBiS.w5orGi7xiFGGPZa81BAi4a1D9nJNuNV99.bYm.Vvye0lnnE1tQbHrL8lJS1TxyxnmzF9_8xoHzAYCrjlz44bvChs_8s69GXAtXxCkZaXtXT3E4G3oCBdEFyOKsS_XddJdtH__zZOvcHbfOw6EcV_0cNzpru4OoyY9CgPaBDTGT1Ks4zThGKosc',
    '__cf_bm': 'aTTQh235xaYlAtpqTExZjmmRWJ_cPC0eENBb_iAC4Ks-1781683952.8882058-1.0.1.1-nua9cCzMairaoSUA6N_RdpMHvzeQK80MdKyw.23P5jH5IBAvT.jrUpN78y6a4dhhImewo0pF.CJRELVo3MiyC5Hpr4r75tba6KFual.3gNun1lZBXFz6R8reagwGeH5mZqY8.NXjRMuzd_WjTjMQlA',
    'JSESSIONID': '0000AP5_6qkBNHR2PXLvHBKI5v1:-1',
    'BVBRANDSID': '5a015647-9ec2-4b58-ab67-c18ba48bde1d',
    'mbox': 'session#79e9843f4ef045ed9e7089d58f042fda#1781685828|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844927966',
    'ftr_ncd': '6',
    'mp_northern_tool_mixpanel': 'eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0',
    'bc_invalidateUrlCache_targeting': '1781683971166',
    'forterToken': '763a290c5fae412fb4d5f776e6e44b19_1781683938236_16071_dUAL43s-mnf-a4_31ck_',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.northerntool.com/products/ingersoll-rand-air-impact-wrench-1in-drive-2100-ft-lbs-torque-d-handle-6in-anvil-model-2850max-6-66473',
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
    'traceparent': '00-30e05abe80b3a3d4d4e40e6c1448c152-fbac77be7abb517a-01',
    'tracestate': 'fb5e963e-d80b97c5@dtr=1;fbac77be7abb517a;1;7d42e83f43a819b7;17816839351085OE2HKCRF02PV588E56ILCD0ICNFVKSK;CMKVPWAPIOEWOWHOBTOWOCBPSLDNFRPU-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'x-dtpc': '4$283935093_487h40vMQRGFIRGGMRUNHGEHGGRMHKKGEAIDEHM-0e0',
    # 'cookie': 'at_check=true; mboxEdgeCluster=41; dtCookieobejhyz0=v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0; BVBRANDID=ddfb812b-ce6b-4a2f-b597-b7af2190e44b; AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg=1; AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg=179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782283889%7C12%7CMCAAMB-1782283889%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781686289s%7CNONE%7CvVersion%7C5.5.0; cc_cookie=%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D; utag_main__sn=1; utag_main_ses_id=1781679091863%3Bexp-session; cookie_consent_accepted=true; utag_main_vapi_domain=northerntool.com; __ogfpid=30d86eed-e934-470c-ab25-b05815b5e4b1; utag_main_customer_id=%3Bexp-session; s_cc=true; utag_main__ss=0%3Bexp-session; _tt_enable_cookie=1; _ttp=01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1; _pin_unauth=dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA; _gcl_au=1.1.322322872.1781679094; _fbp=fb.1.1781679094536.892100857478688977; _gid=GA1.2.928821069.1781679095; __qca=P1-165440bc-d3a7-4c11-9b21-b7051e853905; bluecoreNV=true; lo-uid=bb203c7c-1781679094266-6aa01a58fbb239a8; lo-visits=1; SearchHistory=%7B%22searchItems%22%3A%5B%22air%22%5D%7D; BVImplmain_site=0394; _alby_user=6cca8467-a95a-4d22-947f-b7d9e0e8fd02; _cfuvid=FIuBf3mdTIk39W2Ar6GJgQB258GJrp8uBMmAQy8ARts-1781683156.7083657-1.0.1.1-hKtTdyvbwiygqotkMjPum2sdz7M50KnfnjGQ7qL3Y6E; _ga=GA1.2.1691627993.1781679095; cto_bundle=UD_TAF9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDRRQkdOdHk0NnB3c28lMkJKWWF0alhlck9Mc3RPVVVMTVJPRlVjVG4wVms5MzBYR3FycUFwWlBxQ3U5RGYlMkIlMkJFVGRQRUVjSnRNZGxBOUtuSEg0MlU2cUslMkI5VzBFWDdzR2cwMWRTY3pIU2xQRm96T2dkUmV2VlFCQ1ZXemRVJTJGY1U2eEElM0QlM0Q; _rdt_uuid=1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17; _uetsid=fa2d9a306a1811f19ee7f79d8e937537; _uetvid=fa2ded206a1811f1b02b0b0283e6745a; page_site_section=undefined; ttcsid=1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781683839820.0::1.3678879.3247055::4746517.27.488.1984::4702526.1961.1678; ttcsid_CKR7SL3C77U0CK802770=1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781683839820.1; s_sq=%5B%5BB%5D%5D; _ga_RE5XGG891L=GS2.1.s1781679094$o1$g1$t1781683926$j60$l0$h0; utag_main__pn=12%3Bexp-session; utag_main__se=100%3Bexp-session; utag_main__st=1781685752577%3Bexp-session; cf_clearance=2Jfnpx770IY1aKTVj22TwyAHImRo5Ncqu4ZgvC.39Fo-1781683952-1.2.1.1-f24SbPnaGQgxKDLc.h0QeS04_T2XgE6JS.0ZOgs1sr.Dedc0GT93_iBAoqQnm2kH29lbGQBl0.UgJRJa6l2HGfXgw_tf6GLCir2pUA73TTInVKoM52uLCjHcuqY4Obd2zH28b7voqNXxaH1UELxRBJbczW6LYjLiHjWfjrCzSS_1xPi3FJXZW8ZWH5QtqDRoFlgfMM7SpBLCWPPratUQYzsmvAhX6dX9sdkON1hwCBySj6XSPS8fIOAV8_3GILyGn8mTICBiS.w5orGi7xiFGGPZa81BAi4a1D9nJNuNV99.bYm.Vvye0lnnE1tQbHrL8lJS1TxyxnmzF9_8xoHzAYCrjlz44bvChs_8s69GXAtXxCkZaXtXT3E4G3oCBdEFyOKsS_XddJdtH__zZOvcHbfOw6EcV_0cNzpru4OoyY9CgPaBDTGT1Ks4zThGKosc; __cf_bm=aTTQh235xaYlAtpqTExZjmmRWJ_cPC0eENBb_iAC4Ks-1781683952.8882058-1.0.1.1-nua9cCzMairaoSUA6N_RdpMHvzeQK80MdKyw.23P5jH5IBAvT.jrUpN78y6a4dhhImewo0pF.CJRELVo3MiyC5Hpr4r75tba6KFual.3gNun1lZBXFz6R8reagwGeH5mZqY8.NXjRMuzd_WjTjMQlA; JSESSIONID=0000AP5_6qkBNHR2PXLvHBKI5v1:-1; BVBRANDSID=5a015647-9ec2-4b58-ab67-c18ba48bde1d; mbox=session#79e9843f4ef045ed9e7089d58f042fda#1781685828|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844927966; ftr_ncd=6; mp_northern_tool_mixpanel=eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0; bc_invalidateUrlCache_targeting=1781683971166; forterToken=763a290c5fae412fb4d5f776e6e44b19_1781683938236_16071_dUAL43s-mnf-a4_31ck_',
}

response = requests.get(
    'https://www.northerntool.com/search/resources/store/6970/productview/byCategory/2057?searchSource=E&_wcf.search.filter.expr=buyable:true&_wcf.search.filter.expr=prices.offer.usd:(%3E=0.00)&catalogId=10101&profileName=NTE_findProductsByCategory_PDP&pageSize=3&pageNumber=1&orderBy=1',
    cookies=cookies,
    headers=headers,
    impersonate="chrome120"
)

if response.status_code == 200:
    # print("sucess")
    json_data = response.json()

    manufacturer =jmespath.search("catalogEntryView[0].manufacturer",json_data)
    
    name1 = jmespath.search("catalogEntryView[0].name",json_data)
    parts = name1.split(", Model#")
    name = parts[0].strip()
    mpn = parts[1].strip() if len(parts) > 1 else None

    sku = jmespath.search("catalogEntryView[0].partNumber",json_data)

    item = jmespath.search("catalogEntryView[0]", json_data)
    inventory = item.get("inventories.total.quantity")  

    if inventory > 0:
         available_to_checkout = True
         in_stock = True
         time_to_stock = "Is_availabel"
    

    print(inventory)


    with open("product_parser.json", "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

else:
    print(response.status_code)







