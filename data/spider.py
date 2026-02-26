import random
import time
from http.client import responses
from time import struct_time
import csv
import requests

headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "priority": "u=1, i",
    "referer": "https://www.douyin.com/root/search/%E7%87%95%E4%BA%91%E5%8D%81%E5%85%AD%E5%A3%B0?aid=46271ee1-aedf-4e05-aacb-314e040ca85a&type=general",
    "sec-ch-ua": "\"Microsoft Edge\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "uifid": "d4579b5b1721ffdd22d8a6ff378781159e3b4e5a1248a83fc8c708ec2606b705157b535cb42117db7bee343d5b9c1a312f6d117a7aa5d27cf3a58de10f2142aaf99fbfff4057847848b6c8228362e9f1e339234881a5bb0b122f6fc1a594492fb0ba33f074b41a515bc4e4eb114515f182fb5360810f83c2bb554bbe58f3016408bc021e78eabcfeeead74123ca4e081a5f8c7a5f05d363cbe66ab00e69855d2",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"
}
cookies = {
    "enter_pc_once": "1",
    "UIFID_TEMP": "d4579b5b1721ffdd22d8a6ff378781159e3b4e5a1248a83fc8c708ec2606b705745fe072a0a578e527af4f0d577dd69f319f5692285d338e6fcdb1e115a01404373700abaa3d6ad8586c5732b5dda990",
    "hevc_supported": "true",
    "fpk1": "U2FsdGVkX1+3q/HCmbi/yIs0qWyZ9aTNOfqd0HT43q368n0lP5au2QZOeSdnFLALiqA0uwqVfor0V7GMlDmxeQ==",
    "fpk2": "d2ad6785d256851dd366703bdc61aa61",
    "__ac_nonce": "06903932d0080312242d",
    "__ac_signature": "_02B4Z6wo00f01nBgxpwAAIDC.i2wqSYMzRZwQMIAAPUq86",
    "UIFID": "d4579b5b1721ffdd22d8a6ff378781159e3b4e5a1248a83fc8c708ec2606b705157b535cb42117db7bee343d5b9c1a312f6d117a7aa5d27cf3a58de10f2142aaf99fbfff4057847848b6c8228362e9f1e339234881a5bb0b122f6fc1a594492fb0ba33f074b41a515bc4e4eb114515f182fb5360810f83c2bb554bbe58f3016408bc021e78eabcfeeead74123ca4e081a5f8c7a5f05d363cbe66ab00e69855d2",
    "douyin.com": "",
    "device_web_cpu_core": "20",
    "device_web_memory_size": "8",
    "architecture": "amd64",
    "dy_swidth": "2560",
    "dy_sheight": "1440",
    "stream_recommend_feed_params": "%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A2560%2C%5C%22screen_height%5C%22%3A1440%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A20%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A50%7D%22",
    "strategyABtestKey": "%221761841970.688%22",
    "is_dash_user": "1",
    "volume_info": "%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Afalse%2C%22volume%22%3A0.5%7D",
    "s_v_web_id": "verify_mhdn7xcp_tyLha7TD_qLRG_4Ylr_8E7i_N4Gf0tkGvP7j",
    "passport_csrf_token": "98cb8c210f95cf31d091cffc3b6fe8c9",
    "passport_csrf_token_default": "98cb8c210f95cf31d091cffc3b6fe8c9",
    "xgplayer_user_id": "963562541207",
    "bd_ticket_guard_client_web_domain": "2",
    "passport_mfa_token": "CjcuSwkDIYipmkhV0LIh5B72Ek9IPc%2F5nva2wTX4PkvwF%2FsjAe6siys6QUhnJWf7R%2FEwmqDggp1%2BGkoKPAAAAAAAAAAAAABPp1qCTJbbjLnRuq0S1bsf07qp6ZCCN8MNIkhZXy%2BXTRVMKEAJl8%2FXNP%2FFKRsJSR3j6hCunYAOGPax0WwgAiIBA227VbM%3D",
    "d_ticket": "936ad4894ca7367a51743af47321d006ae303",
    "passport_assist_user": "CkH58tG6vYra5Me4JD6oiVnCujqmGP6rl985bfr9q58Fv1PMHZOB1pyksgtZ1MIc6_1hPMUhP7GMdgTPkMv9JFtyyBpKCjwAAAAAAAAAAAAAT6cd8FImJ_fBU7fR5tjBKJwtZe8tGCiXw3RbDqEzAxkBnO29SfucvpN59-yosPO-8RsQrp2ADhiJr9ZUIAEiAQPMei-P",
    "n_mh": "MmKZj9p-WdTNbD5Uumg5TplU2vIDU_JWz5NbUqZ9hG8",
    "passport_auth_status": "c22a2d6c6c5875cea4739e0ad6388f9f%2C",
    "passport_auth_status_ss": "c22a2d6c6c5875cea4739e0ad6388f9f%2C",
    "sid_guard": "1c18712e2bf388d493c0db4772645754%7C1761841992%7C5183999%7CMon%2C+29-Dec-2025+16%3A33%3A11+GMT",
    "uid_tt": "0b6ca2eaed755f6346b7a42cb93abd1b",
    "uid_tt_ss": "0b6ca2eaed755f6346b7a42cb93abd1b",
    "sid_tt": "1c18712e2bf388d493c0db4772645754",
    "sessionid": "1c18712e2bf388d493c0db4772645754",
    "sessionid_ss": "1c18712e2bf388d493c0db4772645754",
    "session_tlb_tag": "sttt%7C11%7CHBhxLivziNSTwNtHcmRXVP_________q6KPUJm7N0BmRKWhJ9wVjgSyZ6NO_no3DAVYcFZkrAIg%3D",
    "is_staff_user": "false",
    "sid_ucp_v1": "1.0.0-KDVhNGIyZWU2NjRmOGQyYWM2ZmQ0ZGMzNWFjYTQ2ZDZmYjA1OGU3ZGYKIQjd1_Csoo3CBxDIpo7IBhjvMSAMMPGyiY0GOAJA8QdIBBoCbGYiIDFjMTg3MTJlMmJmMzg4ZDQ5M2MwZGI0NzcyNjQ1NzU0",
    "ssid_ucp_v1": "1.0.0-KDVhNGIyZWU2NjRmOGQyYWM2ZmQ0ZGMzNWFjYTQ2ZDZmYjA1OGU3ZGYKIQjd1_Csoo3CBxDIpo7IBhjvMSAMMPGyiY0GOAJA8QdIBBoCbGYiIDFjMTg3MTJlMmJmMzg4ZDQ5M2MwZGI0NzcyNjQ1NzU0",
    "_bd_ticket_crypt_cookie": "ad7681aa8fd76de664e346f1f8de15bf",
    "__security_mc_1_s_sdk_sign_data_key_web_protect": "0e776b70-44f0-9420",
    "__security_mc_1_s_sdk_cert_key": "acf8fb5e-4600-8fd9",
    "__security_mc_1_s_sdk_crypt_sdk": "9b2eaa06-478f-b373",
    "__security_server_data_status": "1",
    "login_time": "1761841991222",
    "SelfTabRedDotControl": "%5B%7B%22id%22%3A%227388113503300618249%22%2C%22u%22%3A69%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227228960543325816890%22%2C%22u%22%3A296%2C%22c%22%3A0%7D%5D",
    "FOLLOW_LIVE_POINT_INFO": "%22MS4wLjABAAAAkXzWXfkoFBX1hpVy1iEx-JKMGJ2YwPpk5jd9BfjB1gVZOagUzLWd-tQsn7x0yKsH%2F1761926400000%2F0%2F1761841992941%2F0%22",
    "bd_ticket_guard_client_data": "eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCTDlJWEcybEVFa3NiMURqazFERURneFVTbUtnQjMyRExFN0FkejBpRUxWR1prYm5zKzY0ZCs2TjIwcng2V0pBTGgySnJzZmtmcHcrRXFxRUNqSmJnSEE9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D",
    "home_can_add_dy_2_desktop": "%221%22",
    "publish_badge_show_info": "%220%2C0%2C0%2C1761841994203%22",
    "xg_device_score": "7.685592433216797",
    "ttwid": "1%7C2ZkYT9-sxU44Dbe-_9zyMpCLLan7ymlhBZO7JVrYpsU%7C1761841997%7C8699619d83b08add5541ac99a276f3e1e3a09b1ed0c445ff76df264c5548e94c",
    "live_use_vvc": "%22false%22",
    "biz_trace_id": "aa2dbc75",
    "bd_ticket_guard_client_data_v2": "eyJyZWVfcHVibGljX2tleSI6IkJMOUlYRzJsRUVrc2IxRGprMURFRGd4VVNtS2dCMzJETEU3QWR6MGlFTFZHWmtibnMrNjRkKzZOMjByeDZXSkFMaDJKcnNma2ZwdytFcXFFQ2pKYmdIQT0iLCJ0c19zaWduIjoidHMuMi4zZGIzMmEzYjEzYWFiMTM5MTBhYmU1NmVlY2JmYjM0MTFjZTUzOWY3NDVlMmE3NjE2Yjg5NWUxM2RmODMwNjg1YzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsInJlcV9jb250ZW50Ijoic2VjX3RzIiwicmVxX3NpZ24iOiJ6MFNjMVU0OEM5UzBSQkMxSkg0MExRcDhXVkhBbklWbmVjN2R0KzJYR1hRPSIsInNlY190cyI6IiNXVEkrclpkNG5mZ0pHTTB0VlFBeDl4L1gxOHVac1ROdUc5SUpkS0pHQ3VBRElmbVNESXI5enVXejR1UzUifQ%3D%3D",
    "SEARCH_RESULT_LIST_TYPE": "%22single%22",
    "odin_tt": "681cd44a1313d7aac5f05cbb46b0ef08f81a6cd80a99c028c2312bcb664dc30042d30edc49b2505d1bc4cd9c85e673ff485bdf9bbd0b90e71086fb085ca6d7ce",
    "stream_player_status_params": "%22%7B%5C%22is_auto_play%5C%22%3A0%2C%5C%22is_full_screen%5C%22%3A0%2C%5C%22is_full_webscreen%5C%22%3A0%2C%5C%22is_mute%5C%22%3A0%2C%5C%22is_speed%5C%22%3A1%2C%5C%22is_visible%5C%22%3A1%7D%22",
    "IsDouyinActive": "true"
}
url = "https://www.douyin.com/aweme/v1/web/search/item/"

def get_time(ctime):
    time_local = time.localtime(ctime)
    str_time = time.strftime("%Y-%m-%d %H:%M:%S", time_local)
    return str_time

def getjson(keyword,offest,count):
    params = {
        "device_platform": "webapp",
        "aid": "6383",
        "channel": "channel_pc_web",
        "search_channel": "aweme_general",
        "enable_history": "1",
        "keyword": keyword,
        "search_source": "search_sug",
        "query_correct_type": "1",
        "is_filter_search": "0",
        "from_group_id": "7566294376886160699",
        "disable_rs": "0",
        "offset": offest,
        "count": count,
        "need_filter_settings": "0",
        "list_type": "single",
        "pc_search_top_1_params": "{\"enable_ai_search_top_1\":1}",
        "search_id": "20251031003351362B5E46C72CCA7166CA",
        "update_version_code": "170400",
        "pc_client_type": "1",
        "pc_libra_divert": "Windows",
        "support_h265": "1",
        "support_dash": "1",
        "cpu_core_num": "20",
        "version_code": "190600",
        "version_name": "19.6.0",
        "cookie_enabled": "true",
        "screen_width": "2560",
        "screen_height": "1440",
        "browser_language": "zh-CN",
        "browser_platform": "Win32",
        "browser_name": "Edge",
        "browser_version": "141.0.0.0",
        "browser_online": "true",
        "engine_name": "Blink",
        "engine_version": "141.0.0.0",
        "os_name": "Windows",
        "os_version": "10",
        "device_memory": "8",
        "platform": "PC",
        "downlink": "10",
        "effective_type": "4g",
        "round_trip_time": "50",
        "webid": "7535639261006005811",
        "uifid": "d4579b5b1721ffdd22d8a6ff378781159e3b4e5a1248a83fc8c708ec2606b705157b535cb42117db7bee343d5b9c1a312f6d117a7aa5d27cf3a58de10f2142aaf99fbfff4057847848b6c8228362e9f1e339234881a5bb0b122f6fc1a594492fb0ba33f074b41a515bc4e4eb114515f182fb5360810f83c2bb554bbe58f3016408bc021e78eabcfeeead74123ca4e081a5f8c7a5f05d363cbe66ab00e69855d2",
        "msToken": "TvITM6qFQfgefKLhu4qXzjlOAm_3eY3E0zZCTyv-vdZR5wPfQrzQJzCJw1lL7uphMSbb-pYpVfnp-hOR4uhhr4kmg7x7zrgb1w33piY5sWo4i-fb7ApE6oWPsYrr8zh9XQ5jVl0zVetEjw9C47FnBRmBPlX-Gci3tfqEPVDrmi4Z",
        "a_bogus": "DX0fktywEN8fKVKb8cB7t5xlY0IANP8y6HTxSwqTSxubOw0OZ8P0MOCRJxFaXtb61bBzioa7mjUMcddbstUiZCekwmpDuikRvtVIVU8o21w6Te4mgrDFCLhFKXMeWbTqeQ59iAjIZUJyZnd-wHQE/p3SeKOF5OShKpxjk2uSP9GX1zyAL3cHPQbpxXNcUeVS"
    }
    time.sleep(random.randint(1, 5))
    response = requests.get(url, headers=headers, cookies=cookies, params=params)

    # print(response.text)
    # print(response)
    return response.json()

def parseData(response):
    minutes = response["video"]["duration"] //1000 //60
    seconds = response["video"]["duration"] //1000 % 60
    global video_dict
    video_dict = {
        '用户名': response['author']['nickname'].strip(),
        '粉丝数量': response['author']['follower_count'],
        '视频描述': response['desc'],
        '视频id': response['aweme_id'],
        '发表时间': get_time(response['create_time']),
        '视频时长':"{:02d}:{:02d}".format(minutes, seconds),
        '点赞数': response['statistics']['digg_count'],
        '收藏数量': response['statistics']['collect_count'],
        '评论数量': response['statistics']['comment_count'],
        '分享数量': response['statistics']['share_count'],
        '下载数量': response['statistics']['download_count'],
    }

    print(video_dict)
    writer.writerow(video_dict)

def search(keyword,offest=0,count=16):
    while True:
        response = getjson(keyword,offest,count)
        feeds = response['data']
        for feed in feeds:
            parseData(feed['aweme_info'])
        if response['has_more'] == 0:
            break

        offest = offest + count
        count = 10


if __name__ == "__main__":
    header = {'用户名','粉丝数量','视频描述','视频id','发表时间','视频时长','点赞数','收藏数量','评论数量','分享数量','下载数量'}
    f = open('data.csv','a',encoding='utf-8',newline='')
    writer = csv.DictWriter(f, header)
    writer.writeheader()
    search("剑来")