# AppsWebhookSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | https, on a public host. | 
**events** | **List[str]** |  | 

## Example

```python
from linkyhub_api.models.apps_webhook_set_request import AppsWebhookSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AppsWebhookSetRequest from a JSON string
apps_webhook_set_request_instance = AppsWebhookSetRequest.from_json(json)
# print the JSON string representation of the object
print(AppsWebhookSetRequest.to_json())

# convert the object into a dict
apps_webhook_set_request_dict = apps_webhook_set_request_instance.to_dict()
# create an instance of AppsWebhookSetRequest from a dict
apps_webhook_set_request_from_dict = AppsWebhookSetRequest.from_dict(apps_webhook_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


