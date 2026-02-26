import csv
import time
import urllib
from http.client import responses
import pandas as pd
import execjs
import requests
from twisted.names.client import query

headers = {
    "cookie": "enter_pc_once=1; UIFID_TEMP=e3b4cbff814331e10738d4b0ca1195207b8054e7f97d772f5caebc86037fab864a658c1ad1d15dcf29333841cf30f6592b9ac1eb4f763fce24e884fe32b492e1d8a96f86b4fa05e8c0ff3a18842d6f5c; hevc_supported=true; home_can_add_dy_2_desktop=%220%22; strategyABtestKey=%221762324026.662%22; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Afalse%2C%22volume%22%3A0.5%7D; passport_csrf_token=54a3b16b5fc2969a2a3d1a101e902049; passport_csrf_token_default=54a3b16b5fc2969a2a3d1a101e902049; bd_ticket_guard_client_web_domain=2; sdk_source_info=7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f273d34333d373531373637333234272927676c715a75776a716a666a69273f2763646976602778; bit_env=wFo_Dfhj2fX_gy3zZN9XrlKElQE3ZHKzpgjzQe2MJBZp4bEiXeWGcof3a2BW58xItoCGDGxFDNqsu8npAASdpdbdB7xGKxPE-yOwEHaEd53DHQMbYSafjCgNZrBiHtOT7-2-xkfdUo1X70a8bV2sclIQm8H-CaxDYxd4nt8VHgbjdeLqBjPXQdHtbxSZVIgg7lCgTj5oqbGKfYDr7xCxKKpgO1Iak7FCtlnthL87ZCNZwwXofEnNEOFW8CFPdtM1v71YsadEt6MO9BRg-wxn_bDxKTeFwAHbDbH5Qsq_TZSNixw94JiQnamjTBAddB7p6rC5G6x_QbEN-atVrcHgvjRfy8Z68NxKQKSKeJjRRp8Op-BAHtQWqE0yQCj8j0T21_H15nTQ4MJhtuUSHS6CDtDR5rJQFyeTdDTFjHZ9qGblXiNzZ6rNQZaAa4CzUYVigdmDCYNgph56JTnSysZCABE2ym_0zyhZXdCQI4hk2e2qARxl5SF1ZrSMrqfJ_dcI4DnTd77Al8yNaH9FzcJf61hZE1ZmLDtdHEPV49Mp2AQ%3D; gulu_source_res=eyJwX2luIjoiNGZkMDlhZDBjMDhiMzdjOWY3ZWI3YzQwNDJiMzA3MTNhZWI5YTVjZWQ4ODdhMTQ2N2U0OWZiNTY5NDljYmZlMSJ9; passport_auth_mix_state=qcvbso3v1mchvkpruibo2wnlsmsfrlrg; passport_assist_user=CkFHDO9YOCMY03HlhlP-8PsgoYHr1DFozP8mjAhiX6te6ctLkQKahHrvFttzJVDWrCl44y1S_oRozN17d9LkjF8OyBpKCjwAAAAAAAAAAAAAT602eWa0YEeVs0jHco9IfQwlJZifhavHPcwgK0aOmAEZ2MFH1IO254QCEzvhNVOl5FQQl92ADhiJr9ZUIAEiAQOc-2bQ; n_mh=MmKZj9p-WdTNbD5Uumg5TplU2vIDU_JWz5NbUqZ9hG8; sid_guard=c9716a3461b05eb9c0a27b29b7b6ce4c%7C1762324067%7C5184000%7CSun%2C+04-Jan-2026+06%3A27%3A47+GMT; uid_tt=ab1869434d323939aabfc2c3a4d130c4; uid_tt_ss=ab1869434d323939aabfc2c3a4d130c4; sid_tt=c9716a3461b05eb9c0a27b29b7b6ce4c; sessionid=c9716a3461b05eb9c0a27b29b7b6ce4c; sessionid_ss=c9716a3461b05eb9c0a27b29b7b6ce4c; session_tlb_tag=sttt%7C12%7CyXFqNGGwXrnAonspt7bOTP_________a2RjjYRGdrCHWjoI-o2iwL1JY0gcIzKLiWojo38ukk-4%3D; is_staff_user=false; sid_ucp_v1=1.0.0-KGVjYWY2ZDg0NGFmMGZhZmU1ZTc0MzFiMmI3NzA1NjcyODA0OTU4OTcKIQjd1_Csoo3CBxDj3KvIBhjvMSAMMPGyiY0GOAdA9AdIBBoCbGYiIGM5NzE2YTM0NjFiMDVlYjljMGEyN2IyOWI3YjZjZTRj; ssid_ucp_v1=1.0.0-KGVjYWY2ZDg0NGFmMGZhZmU1ZTc0MzFiMmI3NzA1NjcyODA0OTU4OTcKIQjd1_Csoo3CBxDj3KvIBhjvMSAMMPGyiY0GOAdA9AdIBBoCbGYiIGM5NzE2YTM0NjFiMDVlYjljMGEyN2IyOWI3YjZjZTRj; _bd_ticket_crypt_cookie=7068a17c47a496b59a81abbb3d2bc7e1; __security_mc_1_s_sdk_sign_data_key_web_protect=09debdd3-4390-b92a; __security_mc_1_s_sdk_cert_key=4d505fee-4a69-9680; __security_mc_1_s_sdk_crypt_sdk=dd8e019e-4dc6-84ad; __security_server_data_status=1; login_time=1762324067378; UIFID=e3b4cbff814331e10738d4b0ca1195207b8054e7f97d772f5caebc86037fab864a658c1ad1d15dcf29333841cf30f659a8741573cec8968550f26929c1043b6da95b4ffdd433c0343dfdc18d78ec3dd19df456e7b2f3ecc74d621d8c96bde8a036eb963ba3f349fc265849f7627dcc8a33c21633dced2757c7683c02ddcfa37b857e33d335f40b932a0f31cac6fb53eef9b2c69c682d50b367b6f83fa61d6d2d; IsDouyinActive=true; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A2560%2C%5C%22screen_height%5C%22%3A1440%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A20%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; SelfTabRedDotControl=%5B%7B%22id%22%3A%227388113503300618249%22%2C%22u%22%3A70%2C%22c%22%3A0%7D%2C%7B%22id%22%3A%227228960543325816890%22%2C%22u%22%3A296%2C%22c%22%3A0%7D%5D; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAAkXzWXfkoFBX1hpVy1iEx-JKMGJ2YwPpk5jd9BfjB1gVZOagUzLWd-tQsn7x0yKsH%2F1762358400000%2F0%2F1762324069020%2F0%22; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCRGd3dGhLN1VSb3RUQWRrVVlhc2JnR1ZDcnluZXZLVzcwcXdYK202VjFGTXNlcDl3cldhaWlGL3IyYjd1d0RnYXR1M1c3NDhQK3dsbXQwNEpYQk42djQ9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; is_dash_user=1; ttwid=1%7Cu6FE-J03dDf04bsm4fmLjy0p-tzayh2y762FokeKCoc%7C1762324070%7C224f41bc36bdba28ee32ced8244236c31a9115aece6b7130170aad731d6de2ed; publish_badge_show_info=%220%2C0%2C0%2C1762324073872%22; biz_trace_id=0ee6737b; bd_ticket_guard_client_data_v2=eyJyZWVfcHVibGljX2tleSI6IkJEZ3d0aEs3VVJvdFRBZGtVWWFzYmdHVkNyeW5ldktXNzBxd1grbTZWMUZNc2VwOXdyV2FpaUYvcjJiN3V3RGdhdHUzVzc0OFArd2xtdDA0SlhCTjZ2ND0iLCJ0c19zaWduIjoidHMuMi40OGViZDA3NzQwYmY5Mjg1Njc5ZGYxZDllYzNmYmJlZDljMGY5MzVmYWE5OTBkNWI0NjE4YTRhMTcxMTVkOWNlYzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsInJlcV9jb250ZW50Ijoic2VjX3RzIiwicmVxX3NpZ24iOiI1YTdXQTBWRklWOTBNbkF6NDZEZEVFK2VXVXd0cmpaNGdpWjNpRmZObHNVPSIsInNlY190cyI6IiNUeGRBcEdtMFVnTEk0b3pURWxnMVNmVmQxWTZuZ2lPcnJGWXNUUDBvZWdLYTRTRXlFdXpkTHVvaUx1VEUifQ%3D%3D; stream_player_status_params=%22%7B%5C%22is_auto_play%5C%22%3A0%2C%5C%22is_full_screen%5C%22%3A0%2C%5C%22is_full_webscreen%5C%22%3A0%2C%5C%22is_mute%5C%22%3A0%2C%5C%22is_speed%5C%22%3A1%2C%5C%22is_visible%5C%22%3A1%7D%22; odin_tt=3926a302f173ad463375880b5828d46744654ba3d21d4860dd0f75bf617b22728565075a1252834e86b9f0620c32621c9f35da5d6e522a235170fcb54b7eeffa",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    "accept":"application/json, text/plain, */*"
}
def get_time(ctime):
    time_local = time.localtime(ctime)
    str_time = time.strftime("%Y-%m-%d %H:%M:%S", time_local)
    return str_time

def get_json(aweme_id,cursor):
    url = f"https://www-hj.douyin.com/aweme/v1/web/comment/list/?aid=6383&aweme_id={aweme_id}&count=20&cursor={cursor}"

    query = urllib.parse.urlparse(url).query
    a_bogus = execjs.compile(open("XB.js").read()).call("sign",query,headers.get("user-agent"))
    video_url = url + "&X-Bogus=" + a_bogus
    time.sleep(1)
# params = {
#     "aweme_id": "7527580390945459496",
#     "cursor": "0",
#     "count": "10",
#     "platform": "PC",
#     "downlink": "10",
#      "msToken": "MrQ7xm7bdixL19amruMZAa3has2gsLWUyw4fPUAGUKJfmlKdRTHbGLCMwJue3-7ENAymJ0NS2_69eezmiJGw8wCnzxD6Rpfr-NqQ1-Np_pwrJYVPOslFYcwaS3OnwO5ZLDUDQX1RaA6xWIfDxMqxnSHx4cTrOXi5WoNX2KVDNgNL",
#      "a_bogus": "YyUVh7Sidp8fOVMSuKsKyXcUi2yANPWy27iKbLVPyNTBOwtPcuPTPPeXjooczTq5/WpiiCM7/V-AOxnbsGUzZH9kzmZkSNkju45cV06o/1igbeTmLr8KC0zzLX0FW5sqa55ciIjIZUryZfn-iNdY/QVS9KYF5Y8hK3Ojk2YCO9aX1M6AE3n-PpGhEhTqKj=="
# }
    response = requests.get(video_url, headers=headers)

    # print(response.text)
    # print(response)

    return response.json()

def parseData(feed, aweme_id):
    ip_label = feed.get("ip_label")
    try:
        username = feed['user']['nickname']
    except:
        username = "暂无用户名"

    comment_dict = {
        '用户名id':feed['user']['uid'],
        '用户名':username,
        '评论时间':get_time(feed['create_time']),
        'IP地址':ip_label,
        '评论内容':feed.get('text',""),
        '点赞数量':feed.get('digg_count',""),
        'aweme_id':aweme_id
    }
    print(comment_dict)
    writer.writerow(comment_dict)

def spier_comment(aweme_id):
    cursor = 0
    page = 1
    while True:
        responses = get_json(aweme_id,cursor)
        try:
            if responses["comments"] is None:
                break

            feeds = responses["comments"]
            for feed in feeds:
                parseData(feed,aweme_id)
            if responses["has_more"] == 0:
                break
            cursor += 20
            page = page + 1
            if page > 15:
                break
        except Exception as e:
            print(f"爬取失败{e}")
            continue

if __name__ == '__main__':
    header = ['用户名id','用户名','评论时间','IP地址','评论内容','点赞数量','aweme_id']
    f = open('comment_data.csv','a',encoding='utf-8',newline='')
    writer = csv.DictWriter(f, header)
    writer.writeheader()
    df = pd.read_csv('data.csv')
    for index, row in df.iterrows():
        spier_comment(row['视频id'])