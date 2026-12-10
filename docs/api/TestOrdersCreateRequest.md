# TestOrdersCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**product_id** | **str** | The product id. | 
**variant_id** | **str** | Required when the product has variants. | [optional] 
**buyer** | [**TestOrdersCreateRequestBuyer**](TestOrdersCreateRequestBuyer.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.test_orders_create_request import TestOrdersCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TestOrdersCreateRequest from a JSON string
test_orders_create_request_instance = TestOrdersCreateRequest.from_json(json)
# print the JSON string representation of the object
print(TestOrdersCreateRequest.to_json())

# convert the object into a dict
test_orders_create_request_dict = test_orders_create_request_instance.to_dict()
# create an instance of TestOrdersCreateRequest from a dict
test_orders_create_request_from_dict = TestOrdersCreateRequest.from_dict(test_orders_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


