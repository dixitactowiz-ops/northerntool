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
    'cf_clearance': 'r87Ik8A7jtXCN9RdWwmSB0ffjtkPQ2CZuM7dMQDer2o-1781689116-1.2.1.1-TlnfvuJGTIqJJXRZhmJJ7fRMXjnutme87BNmMtcPvyJWvQ8.eTgh9dUZ6Snt2yNqtZoJvFNzSW38_Tve.7Xcqqon5VAjXhwJILTGbVfggAURM6nWujVWZHOg9RZI.bdCQ9U9WkJQkrk8n5qCnEbi4s9FaC8Uh5VDwLSufbFTibMUy4iSh.QvZj7OVTeCKdAv55DfzprvIug05l_aPGfCEJRvwhM5F1_bmLzeLU8bhGKGy0fqVAv0m1iVgmLZRjher.tQV3BlWYbuyPvgS2ED8CSxcv4mADGroauMqTXN2eFwUdAT.t8blF774MnmN_qZs88WZcz0IETWGGOho5mFpMXpUfsTCpagnNjzOiPPvhWZmlwurUfSuJ4qOtvAO.yOrAqrZf7KfFxLUMwCK_.3nLA09su56C05suwIGvs.jerEthtefHnT0DGvGjHpahtD',
    'CartCountBeforeMerging': '{"guestCartCount":113}',
    'utag_main__sn': '3',
    'utag_main_ses_id': '1781695712561%3Bexp-session',
    'utag_main_customer_id': '%3Bexp-session',
    'utag_main__ss': '0%3Bexp-session',
    'mboxEdgeCluster': '35',
    'utag_main__pn': '3%3Bexp-session',
    '_cfuvid': 'q84eMdOA0eS.b0EaCb2GpHBzj9vO5s.lGNBDdUYvxOI-1781695923.5933287-1.0.1.1-f4RW2srNsPasFxGU0xmLftk9NsgtrYBHCd_.wOZQlcU',
    'BVBRANDSID': 'ccca79c2-3d2e-43c7-87e6-141c7a1bacf9',
    'mp_northern_tool_mixpanel': 'eyJkaXN0aW5jdF9pZCI6ICIxOWVkNDU5ODJiZDJmMy0wYmVjMDY4OGQ4ZTk1NDgtMjYwNjEwNTEtZTEwMDAtMTllZDQ1OTgyYmUxMWE1IiwiYmNfcGVyc2lzdF91cGRhdGVkIjogMTc4MTY4OTUxNTE0OCwic2l0ZUNhcnQiOiB7InRvdGFsVmFsdWUiOiA5NTk5Ljg4LCJudW1iZXJPZkRpc2NvdW50ZWRQcm9kdWN0cyI6IDAsImRpc2NvdW50SXNBcHBsaWVkIjogZmFsc2UsImxhc3RDYXJ0ZWRJdGVtIjogWwogICAgeyJpZCI6ICI2NjQ3MyJ9Cl19fQ',
    'AMCV_C1D7337B54F62DE60A4C98A1%40AdobeOrg': '179643557%7CMCIDTS%7C20622%7CMCMID%7C25463708460546692423521976367020208544%7CMCAAMLH-1782300746%7C9%7CMCAAMB-1782300746%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1781703146s%7CNONE%7CvVersion%7C5.5.0',
    'cto_bundle': 'j3Pod19kQnZ0aGxJWHhZSUNob0k3UGclMkJCbCUyRlR4aEQxc041ZTd4ZjNFSWRMczNiVDRSMXVYY01UeCUyQnZFejd4MmV5Q3dXVWxFdFN6MGNxVnJGSDdiWjFuY0J5dnhidVRXczZEUnBSazNTeGptZ0t5dFJNSnRwT2diSnZxbUk4VHIlMkZaek0lMkZSQ2lPY0l2Y0hLdE41OFNFZjRkTVVBJTNEJTNE',
    'forterToken': '763a290c5fae412fb4d5f776e6e44b19_1781695921793_22392_dUAL43-mnf-a4_31ck_',
    '_rdt_uuid': '1781679093399.2566e3d6-9225-476a-a3cb-0c6330faab17',
    '_ga': 'GA1.2.1691627993.1781679095',
    '__cf_bm': 'IL9FysA8MeZn7SOcE_V9C0U95kOtUnYBA1MoeOsPFgE-1781696724.6478732-1.0.1.1-SQulFX8cnp71ALWu08TZ8TQ1K58JY4llIn4iFF7tyI5m6nQX4yEclYwmfb92BiUfDT9WINKOtoPwZsyefKay47FRtnfx5nAahXPxkvKPKk8oOsJ6KLNitVYx2hsgLlNgBsoeVt7VKbA0YftXdB_.Jg',
    '_uetsid': 'fa2d9a306a1811f19ee7f79d8e937537',
    '_uetvid': 'fa2ded206a1811f1b02b0b0283e6745a',
    '_ga_RE5XGG891L': 'GS2.1.s1781695709$o3$g1$t1781696727$j57$l0$h0',
    'utag_main__se': '24%3Bexp-session',
    'utag_main__st': '1781698527885%3Bexp-session',
    'page_site_section': 'undefined',
    'mbox': 'PC#79e9843f4ef045ed9e7089d58f042fda.35_0#1844940984|session#f389e945d00647c5a8d5c45de5b9c75e#1781698592',
    'lo-visits': '12',
    'JSESSIONID': '0000I92D_Nd70zJBN0vNhn_CTJz:-1',
    'ttcsid': '1781695857201::8fuYY3dYW_ADd8tJYrdr.3.1781697419847.0::1.869846.114459::1562633.30.284.16066::1551066.1463.15665',
    'ttcsid_CKR7SL3C77U0CK802770': '1781695708824::TflvRNz8j0rx8gQ4qF6o.2.1781697419847.1',
    's_sq': 'ntool-dev%3D%2526c.%2526a.%2526activitymap.%2526page%253Dplp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520impact%252520wrenches%2526link%253DLoad%252520More%2526region%253Dmain-content%2526pageIDType%253D1%2526.activitymap%2526.a%2526.c%2526pid%253Dplp%252520%25257C%252520air%252520tools%252520%25252B%252520compressors%252520%25257C%252520air%252520tools%252520%25252B%252520accessories%252520%25257C%252520air%252520impact%252520wrenches%2526pidt%253D1%2526oid%253Dfunctionzr%252528%252529%25257B%25257D%2526oidt%253D2%2526ot%253DBUTTON',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.northerntool.com/categories/air-impact-wrenches',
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
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'wcpersonalization': '1781686757224-986',
    'wctoken': '10674033%2CmTFADF39h5V%2BAd8ku4mD6IYkTJJE0EaYPO2lUKg2OwzqbUqPIR%2BNPi2hrubuJgzD0fB88iFtgHoKmb%2FIIZEAAyTIxZt%2FPR9a1wBxBrPvj8%2BSuXHSxy2Di6MBPBIwlPDAVLxw4sVumhGEjixDPWa78osOCFGGfndkVyAUHsUFdyPxptUEzbDQnwGXkmrUP5ym1VeRV9pp7542nw5%2FLXatDRulQSczBQNSDVu7lEKJvTYff%2FCgG3rVxHl6DJAaQE4eKDl7qH85OYN5C3HyIYzKLA%3D%3D',
    'wctrustedtoken': '10674033%2CEswdKxYBmdtr8pXiC3zlfaKVPvmJluQEQqh0hsCEgt4%3D',
    }

product_count = 165
page = (product_count + 47) // 48

print(page)

for i in range(1,page+1):

    response = requests.get(
        f'https://www.northerntool.com/search/resources/store/6970/productview/byCategory/2057?searchSource=E&_wcf.search.filter.expr=buyable:true&_wcf.search.filter.expr=prices.offer.usd:(%3E=0.00)&catalogId=10101&profileName=NTE_findProductsByCategory&pageSize=48&pageNumber={i}&orderBy=1',
        cookies=cookies,
        headers=headers,
        impersonate="chrome120"
    )


    if response.status_code == 200:
        # print("sucess")

        json_data = response.json()
        title = jmespath.search("catalogEntryView[*].shortDescription",json_data)
        url = jmespath.search("catalogEntryView[*].seo.href",json_data)
        print(len(url))


        with open("sub_catagary3.json", "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)

    else:
        print(response.status_code)

