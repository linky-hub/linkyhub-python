# PagesClickWebhookSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Public https URL, or null to remove. | 
**secret** | **str** | Omit to keep the current one (or generate one for a new webhook). | [optional] 

## Example

```python
from linkyhub_api.models.pages_click_webhook_set_request import PagesClickWebhookSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesClickWebhookSetRequest from a JSON string
pages_click_webhook_set_request_instance = PagesClickWebhookSetRequest.from_json(json)
# print the JSON string representation of the object
print(PagesClickWebhookSetRequest.to_json())

# convert the object into a dict
pages_click_webhook_set_request_dict = pages_click_webhook_set_request_instance.to_dict()
# create an instance of PagesClickWebhookSetRequest from a dict
pages_click_webhook_set_request_from_dict = PagesClickWebhookSetRequest.from_dict(pages_click_webhook_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


