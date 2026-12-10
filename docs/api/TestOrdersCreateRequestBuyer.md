# TestOrdersCreateRequestBuyer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**shipping_address** | [**TestOrdersCreateRequestBuyerShippingAddress**](TestOrdersCreateRequestBuyerShippingAddress.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.test_orders_create_request_buyer import TestOrdersCreateRequestBuyer

# TODO update the JSON string below
json = "{}"
# create an instance of TestOrdersCreateRequestBuyer from a JSON string
test_orders_create_request_buyer_instance = TestOrdersCreateRequestBuyer.from_json(json)
# print the JSON string representation of the object
print(TestOrdersCreateRequestBuyer.to_json())

# convert the object into a dict
test_orders_create_request_buyer_dict = test_orders_create_request_buyer_instance.to_dict()
# create an instance of TestOrdersCreateRequestBuyer from a dict
test_orders_create_request_buyer_from_dict = TestOrdersCreateRequestBuyer.from_dict(test_orders_create_request_buyer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


