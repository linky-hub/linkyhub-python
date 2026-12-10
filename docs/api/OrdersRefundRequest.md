# OrdersRefundRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount_cents** | **int** | Omitted: everything not yet refunded. | [optional] 
**reason** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.orders_refund_request import OrdersRefundRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OrdersRefundRequest from a JSON string
orders_refund_request_instance = OrdersRefundRequest.from_json(json)
# print the JSON string representation of the object
print(OrdersRefundRequest.to_json())

# convert the object into a dict
orders_refund_request_dict = orders_refund_request_instance.to_dict()
# create an instance of OrdersRefundRequest from a dict
orders_refund_request_from_dict = OrdersRefundRequest.from_dict(orders_refund_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


