# MailConnectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel** | **str** |  | 
**kind** | **str** | A provider kind from GET /mail/providers. | 
**values** | **Dict[str, str]** | The kind’s credentialFields; passed straight to the provider gateway and never stored. | 

## Example

```python
from linkyhub_api.models.mail_connect_request import MailConnectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MailConnectRequest from a JSON string
mail_connect_request_instance = MailConnectRequest.from_json(json)
# print the JSON string representation of the object
print(MailConnectRequest.to_json())

# convert the object into a dict
mail_connect_request_dict = mail_connect_request_instance.to_dict()
# create an instance of MailConnectRequest from a dict
mail_connect_request_from_dict = MailConnectRequest.from_dict(mail_connect_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


