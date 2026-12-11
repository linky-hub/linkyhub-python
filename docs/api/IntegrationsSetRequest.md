# IntegrationsSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credentials** | [**IntegrationsSetRequestCredentials**](IntegrationsSetRequestCredentials.md) |  | 

## Example

```python
from linkyhub_api.models.integrations_set_request import IntegrationsSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of IntegrationsSetRequest from a JSON string
integrations_set_request_instance = IntegrationsSetRequest.from_json(json)
# print the JSON string representation of the object
print(IntegrationsSetRequest.to_json())

# convert the object into a dict
integrations_set_request_dict = integrations_set_request_instance.to_dict()
# create an instance of IntegrationsSetRequest from a dict
integrations_set_request_from_dict = IntegrationsSetRequest.from_dict(integrations_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


