# WebhookOrderPaidRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Also the webhook-id header; the same on every retry. | 
**type** | **object** |  | 
**timestamp** | **float** |  | [optional] 
**creator** | [**WebhookOrderPaidRequestCreator**](WebhookOrderPaidRequestCreator.md) |  | 
**data** | **object** |  | 

## Example

```python
from linkyhub_api.models.webhook_order_paid_request import WebhookOrderPaidRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookOrderPaidRequest from a JSON string
webhook_order_paid_request_instance = WebhookOrderPaidRequest.from_json(json)
# print the JSON string representation of the object
print(WebhookOrderPaidRequest.to_json())

# convert the object into a dict
webhook_order_paid_request_dict = webhook_order_paid_request_instance.to_dict()
# create an instance of WebhookOrderPaidRequest from a dict
webhook_order_paid_request_from_dict = WebhookOrderPaidRequest.from_dict(webhook_order_paid_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


