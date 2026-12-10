# WebhookOrderPaidRequestCreator


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The creator’s access-token &#x60;sub&#x60;. | 

## Example

```python
from linkyhub_api.models.webhook_order_paid_request_creator import WebhookOrderPaidRequestCreator

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookOrderPaidRequestCreator from a JSON string
webhook_order_paid_request_creator_instance = WebhookOrderPaidRequestCreator.from_json(json)
# print the JSON string representation of the object
print(WebhookOrderPaidRequestCreator.to_json())

# convert the object into a dict
webhook_order_paid_request_creator_dict = webhook_order_paid_request_creator_instance.to_dict()
# create an instance of WebhookOrderPaidRequestCreator from a dict
webhook_order_paid_request_creator_from_dict = WebhookOrderPaidRequestCreator.from_dict(webhook_order_paid_request_creator_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


