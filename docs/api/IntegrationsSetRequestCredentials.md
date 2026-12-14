# IntegrationsSetRequestCredentials


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key** | **str** |  | [optional] 
**list_id** | **str** |  | [optional] 
**server_prefix** | **str** |  | [optional] 
**publication_id** | **str** |  | [optional] 
**webhook_url** | **str** |  | [optional] 
**webhook_secret** | **str** |  | [optional] 
**tag_api_key** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.integrations_set_request_credentials import IntegrationsSetRequestCredentials

# TODO update the JSON string below
json = "{}"
# create an instance of IntegrationsSetRequestCredentials from a JSON string
integrations_set_request_credentials_instance = IntegrationsSetRequestCredentials.from_json(json)
# print the JSON string representation of the object
print(IntegrationsSetRequestCredentials.to_json())

# convert the object into a dict
integrations_set_request_credentials_dict = integrations_set_request_credentials_instance.to_dict()
# create an instance of IntegrationsSetRequestCredentials from a dict
integrations_set_request_credentials_from_dict = IntegrationsSetRequestCredentials.from_dict(integrations_set_request_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


