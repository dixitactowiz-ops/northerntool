from curl_cffi import requests
import jmespath
import json
import os
import hashlib
import gzip


def read_html_direct_gzip(gz_file="output.html.gz"):
    with gzip.open(gz_file, "rt", encoding="utf-8") as f:
        return f.read()

def write_html_direct_gzip(html_data, gz_file="output.html.gz"):
    with gzip.open(gz_file, "wt", encoding="utf-8") as f:
        f.write(html_data)
    return gz_file

cookies = {
    'at_check': 'true',
    'mboxEdgeCluster': '41',
    'cf_clearance': 'aShUi8Lv2TIkBn3een9z0vYkhk.ujr9K11Zqe7ZxayQ-1781679088-1.2.1.1-WxsR00XJaXwLjkyvXlZsHosYDYyVE0wHN3cNGGKklFpm8qkESZau6ff0Eu0ll9gAYGyMaCK.icrzR_V.R6mcWgihBs5n8TsfaVTJHc4pez56zNcdr1TVTlK92ddLAgU.AakgIJowpzldOkAJINxLkdGvu2WGuAf_rC2qBt63QCJ_cbgEG7fqDRpGPx4u88IPTU0l0Y8qynbDJjEvk9XEvQZCUJvc7_ciXVHqI7BTLpc_WKf6Q9MA.vLFCu02WW3q.CzIhm8k9r7_zUDYWO0KaADGEtI1aep69Ttz_y6bX609X0a32KvHo6BhNkFaAS612wqQhYyjoc7ze_so9lmSWjrFzjiUmXO3lIcNTjAZQtRef1LP.EDLupcI2XG.rg_n6IkHRUSBPOQ1EAOMXnNLQ7biHyw8f6lBPkFFT61AA.tThBQumBTNe8rfhNAC1JbG',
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
    '_rdt_uuid': '1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17',
    '_uetsid': 'fa2d9a306a1811f19ee7f79d8e937537',
    '_uetvid': 'fa2ded206a1811f1b02b0b0283e6745a',
    '_pin_unauth': 'dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA',
    'cto_bundle': '9uDC9F9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDZOZERqdUxPZzVKakw0V1ZhQkklMkJYb1hDOGFzaE1UU0ZobnlJdXFvZXRzZnpiMEZjaEhtUmprdGRUWHBnWEc4MUl6djFyZUQxMXhkVENUVWtmN2RUc3RmU0VhUjZtdmI4bWljMmh4NFg2UE80ZEhVOEhCNW1YWEZqZ1NVcGNWSUFBJTNEJTNE',
    '_gcl_au': '1.1.322322872.1781679094',
    '_fbp': 'fb.1.1781679094536.892100857478688977',
    '_gid': 'GA1.2.928821069.1781679095',
    '_ga': 'GA1.1.1691627993.1781679095',
    'mp_northern_tool_mixpanel': 'eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0',
    '__qca': 'P1-165440bc-d3a7-4c11-9b21-b7051e853905',
    'bc_invalidateUrlCache_targeting': '1781679097496',
    'bluecoreNV': 'true',
    'lo-uid': 'bb203c7c-1781679094266-6aa01a58fbb239a8',
    'lo-visits': '1',
    's_sq': '%5B%5BB%5D%5D',
    'page_site_section': 'categories | all',
    'JSESSIONID': '0000hhNslHKLslrFHipbCyZ4Ub6:-1',
    'ttcsid_CKR7SL3C77U0CK802770': '1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781679204841.1',
    '__cf_bm': '6qkf1bkZzHFnwFjkQfMXS84LoFmhSOyrqnGhVJRzfls-1781679267.898559-1.0.1.1-GUQisMJ3LsqYs_FQ.Fon62la3d27RTEPixCjLv7f6GCfZ5EN5ZNr34XVRITBeSD30cid3nehW7jpysf.F2CJe7bcJ1nWaQWsz2SFbLqsEpCB2T8KP1jcHf5p66YCYCO.ZwKnZhQ8neSdcPknSI3u8Q',
    'ttcsid': '1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781679204841.0::1.110637.0::110496.2.266.311::244142.88.119',
    '_cfuvid': 'MYEaCflFU1YwsilrKodVOix8O_v14pIHCwdFQ1it4g0-1781679358.2592087-1.0.1.1-qyatl65QCrdQ8ZVie6kuiGd2fP0leQM.mS4WcCWyjVw',
    '_ga_RE5XGG891L': 'GS2.1.s1781679094$o1$g1$t1781679359$j60$l0$h0',
    'forterToken': '763a290c5fae412fb4d5f776e6e44b19_1781679366601__UDF43-m4_31ck',
    'utag_main__pn': '2%3Bexp-session',
    'utag_main__se': '11%3Bexp-session',
    'utag_main__st': '1781681166730%3Bexp-session',
    'mbox': 'session#79e9843f4ef045ed9e7089d58f042fda#1781681228|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844924168',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.northerntool.com/all-categories',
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
    'traceparent': '00-98e62c374ed08c8163f0b7a0b50b8bb8-16283508c7f7d78f-01',
    'tracestate': 'fb5e963e-d80b97c5@dtr=1;16283508c7f7d78f;1;7d42e83f43a819b7;1781679360156N129725RR24MDSGOL1K8V17AVC7BEMUV;KKSPHUHMBPHPNMNEFDHVNAHNKTASMGNL-0',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'x-dtpc': '4$279360139_991h15vPUHGKITNTKMVHMUBPUERRPEJMUQGPKUC-0e0',
    # 'cookie': 'at_check=true; mboxEdgeCluster=41; cf_clearance=aShUi8Lv2TIkBn3een9z0vYkhk.ujr9K11Zqe7ZxayQ-1781679088-1.2.1.1-WxsR00XJaXwLjkyvXlZsHosYDYyVE0wHN3cNGGKklFpm8qkESZau6ff0Eu0ll9gAYGyMaCK.icrzR_V.R6mcWgihBs5n8TsfaVTJHc4pez56zNcdr1TVTlK92ddLAgU.AakgIJowpzldOkAJINxLkdGvu2WGuAf_rC2qBt63QCJ_cbgEG7fqDRpGPx4u88IPTU0l0Y8qynbDJjEvk9XEvQZCUJvc7_ciXVHqI7BTLpc_WKf6Q9MA.vLFCu02WW3q.CzIhm8k9r7_zUDYWO0KaADGEtI1aep69Ttz_y6bX609X0a32KvHo6BhNkFaAS612wqQhYyjoc7ze_so9lmSWjrFzjiUmXO3lIcNTjAZQtRef1LP.EDLupcI2XG.rg_n6IkHRUSBPOQ1EAOMXnNLQ7biHyw8f6lBPkFFT61AA.tThBQumBTNe8rfhNAC1JbG; dtCookieobejhyz0=v_4_srv_4_sn_21283C21F80468285FAD6C2CB55DC62A_perc_100000_ol_0_mul_1_app-3A7d42e83f43a819b7_0; BVBRANDID=ddfb812b-ce6b-4a2f-b597-b7af2190e44b; BVBRANDSID=7287f1b4-cc63-4d72-800e-649f6bd3a531; AMCVS_C1D7337B54F62DE60A4C98A1%40AdobeOrg=1; AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg=179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782283889%7C12%7CMCAAMB-1782283889%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781686289s%7CNONE%7CvVersion%7C5.5.0; cc_cookie=%7B%22categories%22%3A%5B%22Necessary%22%2C%22Functional%22%2C%22Performance%22%2C%22Targeting%22%5D%2C%22revision%22%3A0%2C%22data%22%3Anull%2C%22consentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22consentId%22%3A%22f996bb14-c2f3-4101-8272-966f472d8f2b%22%2C%22services%22%3A%7B%22Necessary%22%3A%5B%5D%2C%22Functional%22%3A%5B%5D%2C%22Performance%22%3A%5B%5D%2C%22Targeting%22%3A%5B%5D%7D%2C%22languageCode%22%3A%22en%22%2C%22lastConsentTimestamp%22%3A%222026-06-17T06%3A51%3A31.855Z%22%2C%22expirationTime%22%3A1797403891856%7D; utag_main__sn=1; utag_main_ses_id=1781679091863%3Bexp-session; cookie_consent_accepted=true; utag_main_vapi_domain=northerntool.com; __ogfpid=30d86eed-e934-470c-ab25-b05815b5e4b1; utag_main_customer_id=%3Bexp-session; s_cc=true; utag_main__ss=0%3Bexp-session; _tt_enable_cookie=1; _ttp=01KVA5JXH8P3GVYVCRXVGMK23A_.tt.1; _rdt_uuid=1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17; _uetsid=fa2d9a306a1811f19ee7f79d8e937537; _uetvid=fa2ded206a1811f1b02b0b0283e6745a; _pin_unauth=dWlkPVl6Wm1OamxtWm1NdFptUXlaQzAwTWpNMUxUZ3dPVFV0TnpFNU1UQXpObUpsTVdNeA; cto_bundle=9uDC9F9kQnZ0aGxJWHhZSUNob0k3UGclMkJCbDZOZERqdUxPZzVKakw0V1ZhQkklMkJYb1hDOGFzaE1UU0ZobnlJdXFvZXRzZnpiMEZjaEhtUmprdGRUWHBnWEc4MUl6djFyZUQxMXhkVENUVWtmN2RUc3RmU0VhUjZtdmI4bWljMmh4NFg2UE80ZEhVOEhCNW1YWEZqZ1NVcGNWSUFBJTNEJTNE; _gcl_au=1.1.322322872.1781679094; _fbp=fb.1.1781679094536.892100857478688977; _gid=GA1.2.928821069.1781679095; _ga=GA1.1.1691627993.1781679095; mp_northern_tool_mixpanel=eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY3OTA5NjUxMX0; __qca=P1-165440bc-d3a7-4c11-9b21-b7051e853905; bc_invalidateUrlCache_targeting=1781679097496; bluecoreNV=true; lo-uid=bb203c7c-1781679094266-6aa01a58fbb239a8; lo-visits=1; s_sq=%5B%5BB%5D%5D; page_site_section=categories | all; JSESSIONID=0000hhNslHKLslrFHipbCyZ4Ub6:-1; ttcsid_CKR7SL3C77U0CK802770=1781679093296::e27DtN87z4Sb61YL4ZOe.1.1781679204841.1; __cf_bm=6qkf1bkZzHFnwFjkQfMXS84LoFmhSOyrqnGhVJRzfls-1781679267.898559-1.0.1.1-GUQisMJ3LsqYs_FQ.Fon62la3d27RTEPixCjLv7f6GCfZ5EN5ZNr34XVRITBeSD30cid3nehW7jpysf.F2CJe7bcJ1nWaQWsz2SFbLqsEpCB2T8KP1jcHf5p66YCYCO.ZwKnZhQ8neSdcPknSI3u8Q; ttcsid=1781679093297::WBlf6u2HdgJAJMljCzxu.1.1781679204841.0::1.110637.0::110496.2.266.311::244142.88.119; _cfuvid=MYEaCflFU1YwsilrKodVOix8O_v14pIHCwdFQ1it4g0-1781679358.2592087-1.0.1.1-qyatl65QCrdQ8ZVie6kuiGd2fP0leQM.mS4WcCWyjVw; _ga_RE5XGG891L=GS2.1.s1781679094$o1$g1$t1781679359$j60$l0$h0; forterToken=763a290c5fae412fb4d5f776e6e44b19_1781679366601__UDF43-m4_31ck; utag_main__pn=2%3Bexp-session; utag_main__se=11%3Bexp-session; utag_main__st=1781681166730%3Bexp-session; mbox=session#79e9843f4ef045ed9e7089d58f042fda#1781681228|PC#79e9843f4ef045ed9e7089d58f042fda.41_0#1844924168',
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
    title = jmespath.search("contents[2].children[*].description",json_data)
    url = jmespath.search("contents[2].children[*].seo.href",json_data)
    print(len(url))


    with open("catagary.json", "w", encoding="utf-8") as f:
        json.dump(json_data, f, indent=2, ensure_ascii=False)
    

# response = getPageDataWithAnyMethod(
#     method="GET",
#     url="https://www.northerntool.com/search/resources/api/v2/categories",
#     pageSavePath=r"C:\Users\dixit.zaveri\Desktop\Tasks\page_save\northen\json_files",
#     type="json",
#     params=params,
#     headers=headers
# )
