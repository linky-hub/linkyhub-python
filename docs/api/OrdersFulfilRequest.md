# OrdersFulfilRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tracking_number** | **str** |  | [optional] 
**carrier** | **str** | e.g. \&quot;USPS\&quot;, \&quot;Royal Mail\&quot;. | [optional] 
**tracking_url** | **str** |  | [optional] 
**notify_buyer** | **bool** | Email the buyer that it shipped, with the tracking. Never sent for a test order. | [optional] 

## Example

```python
from linkyhub_api.models.orders_fulfil_request import OrdersFulfilRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OrdersFulfilRequest from a JSON string
orders_fulfil_request_instance = OrdersFulfilRequest.from_json(json)
# print the JSON string representation of the object
print(OrdersFulfilRequest.to_json())

# convert the object into a dict
orders_fulfil_request_dict = orders_fulfil_request_instance.to_dict()
# create an instance of OrdersFulfilRequest from a dict
orders_fulfil_request_from_dict = OrdersFulfilRequest.from_dict(orders_fulfil_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


