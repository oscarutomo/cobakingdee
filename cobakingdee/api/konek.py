import frappe
import os
import json
import logging

from k3cloud_webapi_sdk.main import K3CloudApiSdk
import time
import unittest

@frappe.whitelist()
def cobakingdee():    
    base_path = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_path, '..', 'conf.ini')
    # 首先构造一个SDK实例
    api_sdk = K3CloudApiSdk("http://8.215.51.123:8090/k3cloud/")
    print(config_path)
    # 然后初始化SDK，需指定相关参数，否则会导致SDK初始化失败而无法使用：

    # 初始化方案一：Init初始化方法，使用conf.ini配置文件
    # config_path:配置文件的相对或绝对路径，建议使用绝对路径
    # config_node:配置文件中的节点名称
    api_sdk.Init(config_path=config_path, config_node='config')
    # para = {
    #     "parameters": [
    #         {
    #             "FORMID": "STK_StockQueryRpt",
    #             "FSCHEMEID": "6760e3871be1c2",
    #             "StartRow": "0",
    #             "Limit": "2000",
    #             "CurQueryId": "",
    #             "FieldKeys": ""
    #         }
    #     ]
    # }
    # url = "Kingdee.K3.SCM.WebApi.ServicesStub.StockReportQueryService.GetReportData,Kingdee.K3.SCM.WebApi.ServicesStub"
    # response = api_sdk.Execute(url,para)
    # print("接口返回结果：" + response)
    # return response
    
    # para =  {"CreateOrgId":100,"Number":"8.B.0.E1LC350.G000","Id":"","IsSortBySeq":"false"}
    # 业务对象标识
    # formId = "BD_MATERIAL"
    # 调用接口
    # response = api_sdk.View(formId, para)

    # print("接口返回结果：" + response)
    # 对返回结果进行解析和校验
    # res = json.loads(response)
    # return res
    # if res["Result"]["ResponseStatus"]["IsSuccess"]:
    #     return True
    # else:
    #     logging.error(res)
    #     return False

    #FMaterialID di BD_SerialMainFile bukan menampilkan material_code tapi ke id database. jadi harus search dari BD_MATERIAL lagi untuk cek FNumbernya
    para =  {
       "FormId":"BD_SerialMainFile",
       "FieldKeys":"FNumber,FMaterialName,FMaterialID,FMaterialMode",
       "FilterString":[{"Left":"(","FieldName":"FNumber","Compare":"=","Value":"10001015001835","Right":")","Logic":"0"}],
       "OrderString":"",
       "TopRowCount":0,
        "StartRow":0,
        "Limit":10,
        "SubSystemId":""
    }    

    # para =  {
    #    "FormId":"BD_MATERIAL",
    #    "FieldKeys":"FName,FNumber,FCreateOrgId,FUseOrgId,FMaterialID",
    #    "FilterString":[{"Left":"(","FieldName":"FNumber","Compare":"=","Value":"8.T.A.AT01.0K00","Right":")","Logic":"0"}],
    #    "OrderString":"",
    #    "TopRowCount":0,
    #    "StartRow":0,
    #    "Limit":10,
    #    "SubSystemId":""
    # }

    
    
    # 调用接口
    response = api_sdk.ExecuteBillQuery(para)
    print("Ini SN Yang DIhasilkan：" + response)
    res = json.loads(response)
    if len(res) > 0:
        return res
    return False
    