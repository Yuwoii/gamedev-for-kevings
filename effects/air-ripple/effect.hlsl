// A heavy blow bends the air: one sharp ring and two weaker ones behind it. It paints nothing. It only moves the picture that is already there.
// Picture(uv) reads that picture. In Unreal it belongs in a post process material.

// How far the picture is pushed at this place. ring: how far the front has run, in heights of the picture.
float2 Push(float2 uv, float2 middle, float wide, float ring, float mistake)
{
	float2 d = (uv - middle) * float2(wide, 1.0);
	float r = length(d), a = atan2(d.y, d.x);
	// Not quite round. A perfect circle looks like a drawn circle.
	float uneven = mistake > 0.5 ? 0.0 : 0.012 * sin(3.0 * a + 1.0) + 0.008 * sin(7.0 * a);
	float crest = clamp(ring * 0.17, 0.010, 0.050), back = (ring * (1.0 + uneven) - r) / crest;
	// The front is sharp, and what follows gets weaker, as on water.
	float wave = sin(3.1416 * back) * exp(-0.75 * max(back, 0.0)) * step(-1.0, back) * (back < 0.0 ? 0.6 : 1.0) * smoothstep(3.6, 2.6, back);
	return d / max(r, 0.001) * float2(1.0 / wide, 1.0) * wave;
}

float4 Effect(float2 uv, float2 size, float time, float Strength, float Reach, float Life, float Split, float Mistake)
{
	float age = frac(time / 1.6) * 1.6 / Life;
	if (age >= 1.0)
	{
		return float4(Picture(uv), 1.0);
	}
	// Fast at first, then slower: the air brakes it.
	float ring = Reach * (1.0 - (1.0 - age) * (1.0 - age));
	float2 push = Push(uv, float2(0.5, 0.60), size.x / size.y, ring, Mistake) * Strength * 0.019 * (1.0 - age);
	// Light comes apart a little at the crest. More than 0.16 looks like a soap bubble.
	float split = Mistake > 0.5 ? 1.4 : Split;
	float2 at = uv - push;
	float3 c = float3(Picture(at + push * split).r, Picture(at).g, Picture(at - push * split).b);
	c *= 1.0 + min(length(push) * (Mistake > 0.5 ? 40.0 : 9.0), Mistake > 0.5 ? 0.8 : 0.16);
	return float4(c, 1.0);
}
