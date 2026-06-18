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
    'BVBRANDSID': '7287f1b4-cc63-4d72-800e-649f6bd3a531',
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
    'bc_invalidateUrlCache_targeting': '1781679910059',
    '_cfuvid': '.IRe_I6YDIbf3YyeDQN3PlYqlwIJs3ToCbrX3bOjV3M-1781679910.1181228-1.0.1.1-Thu4Gdpz0gDj9dSs81T5I.GrjqcRzQtZfoOjZbFwiS8',
    'cf_clearance': '7DmDhd5LyxmX89HKYOuw6ZTzZvb9P9OtRsVsoI4aohc-1781679943-1.2.1.1-kV1V_qsuX6sC0UCbqffYdiOLyIZbu5Fwt_jz8nbwLa4Prx.aI8tCctbkChykl9_pwQDhWTSIfpYU6AFTBBCmIqTr5Xyui_cKMl6qyxPADSEhjkeamCGDUKW4nide7hzZCCTYRsI_.vOPsGbv3R3pz6evYOrQqVmzYtHzQ16ufGFjmrcLk5U7pG0CQ6V0uRZP4omI2Y8onRpHEtLGdVSZ858pLQ6oAOyfjDELHrKBSB9IpgdeDBMyQJrTqoZ2p3PhY9SmUY7C2CYNBpInxw7YRXSAsBfpZfxgVjQ5l.6ELml6tLK4iHgZezjzmmaqplCnJBlnzTQd31m27LKeePJWNtSD6s5rW1eB_fvtYcgC9B2nrSuyts0wcTRupZ4QMDbKmW0kimfR.W8uGgKt5eB_FG87joenO0TtIXjHboYop2buwkymCyaXjLHBGFqa0Tv_',
    '__cf_bm': '2q.YcRbCca_ommVpDVe3KT6D4cDExXFgfi7ohPe6_4s-1781679943.9739327-1.0.1.1-NMCwPHRpOsjEfhkljrZQ1wdtbybIZAC6o16SMT3MehsGTUM3App6GoAl0QWt9ha9kRgY_jzZGvs_6akJlTyZ1ppIsadCDZ4ih_bqa.1OIREdfGLTRdUAIF5dzyEUo75j5O3T03RR2fStqbZwnW8_TA',
    'JSESSIONID': '0000uLCh30G6isvju_Zaa3VUyYL:-1',
    'mp_northern_tool_mixpanel': 'eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0',
    '_rdt_uuid': '1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17',
    '_ga': 'GA1.2.1691627993.1781679095',
    'cto_bundle': 'BUnZn19kQnZ0aGxJWHhZSUNob0k3UGclMkJCbHdPam5pZkZNRWxZbE1NZTJQTSUyQjlVUFczZHZRVkZvVzhiTnJLMlpCVFlnRVMlMkJVUEJzcExNVndoR0s1VCUyRnI4c01WeUVRS0QwcUZSYkhRUWRjdUJLSDFJTTE2cVh1TzF6OTRNUHU2JTJCZm92cjdzbFJEaEtUTk1FVGtaRzhjRk1mUGV3JTNEJTNE',
    '_uetsid': 'fa2d9a306a1811f19ee7f79d8e937537',
    '_uetvid': 'fa2ded206a1811f1b02b0b0283e6745a',
    's_sq': '%5B%5BB%5D%5D',
    'page_site_section': 'categories | air tools + compressors',
    'ttcsid_CKR7SL3C77U0CK802770': '1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781680486371.1',
    'ttcsid': '1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781680486371.0::1.1391862.1169602::1390806.9.364.470::1401900.530.118',
    '_ga_RE5XGG891L': 'GS2.1.s1781679094$o1$g1$t1781680500$j45$l0$h0',
    'mbox': 'session#79e9843f4ef045ed9e7089d58f042fda#1781682365|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844925305',
    'forterToken': '763a290c5fae412fb4d5f776e6e44b19_1781680504762__UDF43-m4_31ck',
    'utag_main__pn': '6%3Bexp-session',
    'utag_main__se': '39%3Bexp-session',
    'utag_main__st': '1781682305037%3Bexp-session',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.northerntool.com/categories/air-tools-accessories',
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
    'traceparent': '00-9d97667fee532cba97bb56b348731101-10362607407fc402-01',
    'tracestate': 'fb5e963e-d80b97c5@dtr=1;10362607407fc402;1;7d42e83f43a819b7;1781680503526I3IPN94FKB7IE43J6ISPAAUH5BTQSCI3;KAKQAVMPVCHHQKVSOPKIWRQTJKMUVJDD-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'x-dtpc': '4$280503510_841h13vUGSLLFEHUPMVSQWIDCSMTKFHFGKDKVOP-0e0',
    # 'cookie': 'at_check=true; mboxEdgeCluster=41; dtCookieobejhyz0=v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0; BVBRANDID=ddfb812b-ce6b-4a2f-b597-b7af2190e44b; BVBRANDSID=7287f1b4-cc63-4d72-800e-649f6bd3a531; AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg=1; AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg=179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782283889%7C12%7CMCAAMB-1782283889%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781686289s%7CNONE%7CvVersion%7C5.5.0; cc_cookie=%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D; utag_main__sn=1; utag_main_ses_id=1781679091863%3Bexp-session; cookie_consent_accepted=true; utag_main_vapi_domain=northerntool.com; __ogfpid=30d86eed-e934-470c-ab25-b05815b5e4b1; utag_main_customer_id=%3Bexp-session; s_cc=true; utag_main__ss=0%3Bexp-session; _tt_enable_cookie=1; _ttp=01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1; _pin_unauth=dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA; _gcl_au=1.1.322322872.1781679094; _fbp=fb.1.1781679094536.892100857478688977; _gid=GA1.2.928821069.1781679095; __qca=P1-165440bc-d3a7-4c11-9b21-b7051e853905; bluecoreNV=true; lo-uid=bb203c7c-1781679094266-6aa01a58fbb239a8; lo-visits=1; SearchHistory=%7B%22searchItems%22%3A%5B%22air%22%5D%7D; bc_invalidateUrlCache_targeting=1781679910059; _cfuvid=.IRe_I6YDIbf3YyeDQN3PlYqlwIJs3ToCbrX3bOjV3M-1781679910.1181228-1.0.1.1-Thu4Gdpz0gDj9dSs81T5I.GrjqcRzQtZfoOjZbFwiS8; cf_clearance=7DmDhd5LyxmX89HKYOuw6ZTzZvb9P9OtRsVsoI4aohc-1781679943-1.2.1.1-kV1V_qsuX6sC0UCbqffYdiOLyIZbu5Fwt_jz8nbwLa4Prx.aI8tCctbkChykl9_pwQDhWTSIfpYU6AFTBBCmIqTr5Xyui_cKMl6qyxPADSEhjkeamCGDUKW4nide7hzZCCTYRsI_.vOPsGbv3R3pz6evYOrQqVmzYtHzQ16ufGFjmrcLk5U7pG0CQ6V0uRZP4omI2Y8onRpHEtLGdVSZ858pLQ6oAOyfjDELHrKBSB9IpgdeDBMyQJrTqoZ2p3PhY9SmUY7C2CYNBpInxw7YRXSAsBfpZfxgVjQ5l.6ELml6tLK4iHgZezjzmmaqplCnJBlnzTQd31m27LKeePJWNtSD6s5rW1eB_fvtYcgC9B2nrSuyts0wcTRupZ4QMDbKmW0kimfR.W8uGgKt5eB_FG87joenO0TtIXjHboYop2buwkymCyaXjLHBGFqa0Tv_; __cf_bm=2q.YcRbCca_ommVpDVe3KT6D4cDExXFgfi7ohPe6_4s-1781679943.9739327-1.0.1.1-NMCwPHRpOsjEfhkljrZQ1wdtbybIZAC6o16SMT3MehsGTUM3App6GoAl0QWt9ha9kRgY_jzZGvs_6akJlTyZ1ppIsadCDZ4ih_bqa.1OIREdfGLTRdUAIF5dzyEUo75j5O3T03RR2fStqbZwnW8_TA; JSESSIONID=0000uLCh30G6isvju_Zaa3VUyYL:-1; mp_northern_tool_mixpanel=eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0; _rdt_uuid=1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17; _ga=GA1.2.1691627993.1781679095; cto_bundle=BUnZn19kQnZ0aGxJWHhZSUNob0k3UGclMkJCbHdPam5pZkZNRWxZbE1NZTJQTSUyQjlVUFczZHZRVkZvVzhiTnJLMlpCVFlnRVMlMkJVUEJzcExNVndoR0s1VCUyRnI4c01WeUVRS0QwcUZSYkhRUWRjdUJLSDFJTTE2cVh1TzF6OTRNUHU2JTJCZm92cjdzbFJEaEtUTk1FVGtaRzhjRk1mUGV3JTNEJTNE; _uetsid=fa2d9a306a1811f19ee7f79d8e937537; _uetvid=fa2ded206a1811f1b02b0b0283e6745a; s_sq=%5B%5BB%5D%5D; page_site_section=categories | air tools + compressors; ttcsid_CKR7SL3C77U0CK802770=1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781680486371.1; ttcsid=1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781680486371.0::1.1391862.1169602::1390806.9.364.470::1401900.530.118; _ga_RE5XGG891L=GS2.1.s1781679094$o1$g1$t1781680500$j45$l0$h0; mbox=session#79e9843f4ef045ed9e7089d58f042fda#1781682365|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844925305; forterToken=763a290c5fae412fb4d5f776e6e44b19_1781680504762__UDF43-m4_31ck; utag_main__pn=6%3Bexp-session; utag_main__se=39%3Bexp-session; utag_main__st=1781682305037%3Bexp-session',
}

params = {
    'storeId': '6970',
    'depthAndLimit': '-1,-1,-1,-1',
    'langId': '-1',
    'orderBy': '1',
}

response = requests.get(
    'https://www.northerntool.com/search/resources/api/v2/categories',
    params=params,
    cookies=cookies,
    headers=headers,
    impersonate="chrome120"
)


if response.status_code == 200:
    # print("sucess")

    json_data = response.json()
    title = jmespath.search("contents[2].children[0].children[6].children[*].name",json_data)
    url = jmespath.search("contents[2].children[0].children[6].children[*].seo.href",json_data)
    product_count = jmespath.search("contents[2].children[0].children[6].children[*].product_count",json_data)
    print(len(url))


    with open("sub_catagary2.json", "w", encoding="utf-8") as f:
        json.dump(json_data, f, indent=2, ensure_ascii=False)

else:
    print(response.status_code)


