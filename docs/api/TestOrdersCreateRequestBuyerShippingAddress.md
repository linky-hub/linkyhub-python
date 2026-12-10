# TestOrdersCreateRequestBuyerShippingAddress

For a physical product; a sample US address when omitted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**line1** | **str** |  | [optional] 
**line2** | **str** |  | [optional] 
**city** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**country** | **str** | ISO 3166-1 alpha-2. | [optional] 
**phone** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.test_orders_create_request_buyer_shipping_address import TestOrdersCreateRequestBuyerShippingAddress

# TODO update the JSON string below
json = "{}"
# create an instance of TestOrdersCreateRequestBuyerShippingAddress from a JSON string
test_orders_create_request_buyer_shipping_address_instance = TestOrdersCreateRequestBuyerShippingAddress.from_json(json)
# print the JSON string representation of the object
print(TestOrdersCreateRequestBuyerShippingAddress.to_json())

# convert the object into a dict
test_orders_create_request_buyer_shipping_address_dict = test_orders_create_request_buyer_shipping_address_instance.to_dict()
# create an instance of TestOrdersCreateRequestBuyerShippingAddress from a dict
test_orders_create_request_buyer_shipping_address_from_dict = TestOrdersCreateRequestBuyerShippingAddress.from_dict(test_orders_create_request_buyer_shipping_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


