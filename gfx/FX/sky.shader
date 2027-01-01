Includes = {
	"constants.fxh"
	"standardfuncsgfx.fxh"
}

PixelShader =
{
	Samplers =
	{
		ReflectionCubeMap =
		{
			Index = 0
			MagFilter = "Linear"
			MinFilter = "Linear"
			MipFilter = "Linear"
			AddressU = "Clamp"
			AddressV = "Clamp"
			Type = "Cube"
		}
	}
}


VertexStruct VS_INPUT_SKY
{
    int2 position			: POSITION;
};

VertexStruct VS_OUTPUT_SKY
{
    float4 position	: PDX_POSITION;
	float3 pos		: TEXCOORD0;
};



VertexShader =
{
	MainCode VertexShader
	[[
		
		VS_OUTPUT_SKY main( const VS_INPUT_SKY VertexIn )
		{
			VS_OUTPUT_SKY VertexOut;
		
			VertexOut.position = float4( VertexIn.position, 1.0f, 1.0f );
			float4 position = mul( InvViewProjMatrix, VertexOut.position );
			position.xyz /= position.w;
			VertexOut.pos = position.xyz;
			return VertexOut;
		}
		
	]]
}

PixelShader =
{
	MainCode PixelShader
	[[
		// Realpolitik: globe. Space around it, all calculated: no new textures.
		float MdrStars( float3 vDir, float vScale, float vRarity )
		{
			float3 vCell = floor( vDir * vScale );
			float vHash = MdrHash( vCell );
			if( vHash <= vRarity ) // performance: most of the sky has none
				return 0.0f;
			float3 vStar = vCell + 0.25f + 0.5f * float3( MdrHash( vCell + 1.7f ), MdrHash( vCell + 3.1f ), MdrHash( vCell + 5.3f ) );
			float vDot = saturate( 1.0f - length( vDir * vScale - vStar ) * 5.0f );
			return vDot * vDot * ( vHash - vRarity ) / ( 1.0f - vRarity );
		}

		// One star: a round point as wide as a pixel, with a glow if it is bright. vPixel is the size of a pixel (radians).
		float3 MdrStar( float3 vSky, float vPixel, float3 vPlace, float vBright, float3 vTint )
		{
			float3 vOff = ( vSky - vPlace ) / vPixel;
			float vFar = dot( vOff, vOff );
			return vTint * vBright * ( exp( -vFar / ( 0.7f + 0.5f * vBright ) ) + 0.05f * vBright * exp( -vFar / ( 9.0f + 13.0f * vBright ) ) );
		}

		float3 MdrBrightStars( float3 vSky, float vPixel )
		{
			float3 vSum = float3( 0.0f, 0.0f, 0.0f );
			// BEGIN globo_estrellas.py
			float vPart = ( vSky.x > 0.0f ? 1.0f : 0.0f ) + ( vSky.y > 0.0f ? 2.0f : 0.0f ) + ( vSky.z > 0.0f ? 4.0f : 0.0f );
			float3 vLong = abs( vSky );
			float vAxis = vLong.x >= max( vLong.y, vLong.z ) ? 0.0f : ( vLong.y >= vLong.z ? 1.0f : 2.0f );
			if( vPart < 0.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.826415f, -0.445104f, -0.344850f ), 1.622f, float3( 1.00f, 0.69f, 0.47f ) ); // Antares
					vSum += MdrStar( vSky, vPixel, float3( -0.792298f, -0.603208f, -0.091672f ), 1.047f, float3( 0.68f, 0.79f, 1.00f ) ); // Shaula
					vSum += MdrStar( vSky, vPixel, float3( -0.727776f, -0.681998f, -0.072257f ), 0.895f, float3( 1.00f, 0.93f, 0.79f ) ); // Sargas
					vSum += MdrStar( vSky, vPixel, float3( -0.788131f, -0.563382f, -0.247892f ), 0.680f, float3( 1.00f, 0.81f, 0.59f ) ); // Larawag
					vSum += MdrStar( vSky, vPixel, float3( -0.800131f, -0.384618f, -0.460282f ), 0.667f, float3( 0.68f, 0.79f, 1.00f ) ); // Dschubba
					vSum += MdrStar( vSky, vPixel, float3( -0.774548f, -0.629727f, -0.059326f ), 0.629f, float3( 0.68f, 0.79f, 1.00f ) ); // Girtab
					vSum += MdrStar( vSky, vPixel, float3( -0.940124f, -0.270936f, -0.206786f ), 0.620f, float3( 0.93f, 0.95f, 1.00f ) ); // Sabik
					vSum += MdrStar( vSky, vPixel, float3( -0.825750f, -0.338902f, -0.450868f ), 0.548f, float3( 0.68f, 0.79f, 1.00f ) ); // Acrab
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.312644f, -0.873177f, -0.373918f ), 3.100f, float3( 1.00f, 0.93f, 0.79f ) ); // Rigil
					vSum += MdrStar( vSky, vPixel, float3( -0.254337f, -0.869236f, -0.423959f ), 2.040f, float3( 0.68f, 0.79f, 1.00f ) ); // Hadar
					vSum += MdrStar( vSky, vPixel, float3( -0.052355f, -0.891798f, -0.449395f ), 1.849f, float3( 0.68f, 0.79f, 1.00f ) ); // Acrux
					vSum += MdrStar( vSky, vPixel, float3( -0.104282f, -0.863307f, -0.493787f ), 1.342f, float3( 0.68f, 0.79f, 1.00f ) ); // Mimosa
					vSum += MdrStar( vSky, vPixel, float3( -0.073556f, -0.839715f, -0.538023f ), 1.047f, float3( 1.00f, 0.69f, 0.47f ) ); // Gacrux
					vSum += MdrStar( vSky, vPixel, float3( -0.340680f, -0.933768f, -0.109610f ), 0.866f, float3( 1.00f, 0.81f, 0.59f ) ); // Atria
					vSum += MdrStar( vSky, vPixel, float3( -0.118301f, -0.754251f, -0.645840f ), 0.735f, float3( 0.93f, 0.95f, 1.00f ) ); // Muhlifain
					vSum += MdrStar( vSky, vPixel, float3( -0.034200f, -0.854912f, -0.517645f ), 0.490f, float3( 0.68f, 0.79f, 1.00f ) ); // Imai
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.356382f, -0.193549f, -0.914073f ), 1.612f, float3( 0.68f, 0.79f, 1.00f ) ); // Spica
					vSum += MdrStar( vSky, vPixel, float3( -0.422694f, -0.592997f, -0.685335f ), 0.790f, float3( 1.00f, 0.81f, 0.59f ) ); // Menkent
					vSum += MdrStar( vSky, vPixel, float3( -0.137158f, -0.397148f, -0.907448f ), 0.537f, float3( 1.00f, 0.93f, 0.79f ) ); // Kraz
				}
			}
			else if( vPart < 1.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.939222f, -0.287695f, -0.187334f ), 3.100f, float3( 0.93f, 0.95f, 1.00f ) ); // Sirius
					vSum += MdrStar( vSky, vPixel, float3( 0.846411f, -0.484352f, -0.221341f ), 1.140f, float3( 0.68f, 0.79f, 1.00f ) ); // Adhara
					vSum += MdrStar( vSky, vPixel, float3( 0.856189f, -0.444479f, -0.263398f ), 0.913f, float3( 1.00f, 0.93f, 0.79f ) ); // Wezen
					vSum += MdrStar( vSky, vPixel, float3( 0.946618f, -0.308353f, -0.093984f ), 0.833f, float3( 0.68f, 0.79f, 1.00f ) ); // Mirzam
					vSum += MdrStar( vSky, vPixel, float3( 0.657316f, -0.642788f, -0.393395f ), 0.698f, float3( 0.68f, 0.79f, 1.00f ) ); // Naos
					vSum += MdrStar( vSky, vPixel, float3( 0.813983f, -0.489382f, -0.312948f ), 0.612f, float3( 0.68f, 0.79f, 1.00f ) ); // Aludra
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.602685f, -0.795473f, -0.063185f ), 3.100f, float3( 0.93f, 0.95f, 1.00f ) ); // Canopus
					vSum += MdrStar( vSky, vPixel, float3( 0.230574f, -0.938010f, -0.258791f ), 1.007f, float3( 0.93f, 0.95f, 1.00f ) ); // Miaplacidus
					vSum += MdrStar( vSky, vPixel, float3( 0.412429f, -0.861718f, -0.295542f ), 0.901f, float3( 1.00f, 0.81f, 0.59f ) ); // Avior
					vSum += MdrStar( vSky, vPixel, float3( 0.434848f, -0.816238f, -0.380345f ), 0.844f, float3( 0.93f, 0.95f, 1.00f ) ); // Alsephina
					vSum += MdrStar( vSky, vPixel, float3( 0.333289f, -0.859674f, -0.387142f ), 0.716f, float3( 1.00f, 0.93f, 0.79f ) ); // Aspidiske
					vSum += MdrStar( vSky, vPixel, float3( 0.495324f, -0.687468f, -0.531077f ), 0.716f, float3( 1.00f, 0.81f, 0.59f ) ); // Suhail
					vSum += MdrStar( vSky, vPixel, float3( 0.657316f, -0.642788f, -0.393395f ), 0.698f, float3( 0.68f, 0.79f, 1.00f ) ); // Naos
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.610001f, -0.150571f, -0.777963f ), 0.833f, float3( 1.00f, 0.81f, 0.59f ) ); // Alphard
				}
			}
			else if( vPart < 2.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.970230f, 0.217462f, -0.106600f ), 0.785f, float3( 0.93f, 0.95f, 1.00f ) ); // Rasalhague
					vSum += MdrStar( vSky, vPixel, float3( -0.719653f, 0.449475f, -0.529218f ), 0.707f, float3( 0.93f, 0.95f, 1.00f ) ); // Alphecca
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.130676f, 0.828647f, -0.544305f ), 0.955f, float3( 0.93f, 0.95f, 1.00f ) ); // Alioth
					vSum += MdrStar( vSky, vPixel, float3( -0.294769f, 0.758248f, -0.581525f ), 0.901f, float3( 0.68f, 0.79f, 1.00f ) ); // Alkaid
					vSum += MdrStar( vSky, vPixel, float3( 0.007942f, 0.999917f, 0.010184f ), 0.833f, float3( 1.00f, 0.93f, 0.79f ) ); // Polaris
					vSum += MdrStar( vSky, vPixel, float3( -0.205769f, 0.818451f, -0.536468f ), 0.801f, float3( 0.93f, 0.95f, 1.00f ) ); // Mizar
					vSum += MdrStar( vSky, vPixel, float3( -0.185017f, 0.962028f, -0.200677f ), 0.780f, float3( 1.00f, 0.81f, 0.59f ) ); // Kochab
					vSum += MdrStar( vSky, vPixel, float3( -0.622582f, 0.782499f, -0.009291f ), 0.707f, float3( 1.00f, 0.81f, 0.59f ) ); // Eltanin
					vSum += MdrStar( vSky, vPixel, float3( 0.015966f, 0.805825f, -0.591939f ), 0.616f, float3( 0.93f, 0.95f, 1.00f ) ); // Phecda
					vSum += MdrStar( vSky, vPixel, float3( -0.036587f, 0.838956f, -0.542969f ), 0.349f, float3( 0.93f, 0.95f, 1.00f ) ); // Megrez
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.526991f, 0.328537f, -0.783801f ), 3.100f, float3( 1.00f, 0.81f, 0.59f ) ); // Arcturus
					vSum += MdrStar( vSky, vPixel, float3( -0.587115f, 0.455079f, -0.669477f ), 0.645f, float3( 1.00f, 0.81f, 0.59f ) ); // Izar
				}
			}
			else if( vPart < 3.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.903830f, 0.090980f, -0.418107f ), 2.434f, float3( 0.93f, 0.95f, 1.00f ) ); // Procyon
					vSum += MdrStar( vSky, vPixel, float3( 0.791159f, 0.469934f, -0.391445f ), 1.442f, float3( 1.00f, 0.81f, 0.59f ) ); // Pollux
					vSum += MdrStar( vSky, vPixel, float3( 0.777724f, 0.528290f, -0.340669f ), 1.082f, float3( 0.93f, 0.95f, 1.00f ) ); // Castor
					vSum += MdrStar( vSky, vPixel, float3( 0.707722f, 0.706489f, 0.001482f ), 0.877f, float3( 0.93f, 0.95f, 1.00f ) ); // Menkalinan
					vSum += MdrStar( vSky, vPixel, float3( 0.946337f, 0.282341f, -0.157259f ), 0.866f, float3( 0.93f, 0.95f, 1.00f ) ); // Alhena
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.115067f, 0.880891f, -0.459120f ), 0.943f, float3( 1.00f, 0.81f, 0.59f ) ); // Dubhe
					vSum += MdrStar( vSky, vPixel, float3( 0.707722f, 0.706489f, 0.001482f ), 0.877f, float3( 0.93f, 0.95f, 1.00f ) ); // Menkalinan
					vSum += MdrStar( vSky, vPixel, float3( 0.007942f, 0.999917f, 0.010184f ), 0.833f, float3( 1.00f, 0.93f, 0.79f ) ); // Polaris
					vSum += MdrStar( vSky, vPixel, float3( 0.138958f, 0.832728f, -0.535961f ), 0.645f, float3( 0.93f, 0.95f, 1.00f ) ); // Merak
					vSum += MdrStar( vSky, vPixel, float3( 0.015966f, 0.805825f, -0.591939f ), 0.616f, float3( 0.93f, 0.95f, 1.00f ) ); // Phecda
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.457755f, 0.207400f, -0.864549f ), 1.257f, float3( 0.68f, 0.79f, 1.00f ) ); // Regulus
					vSum += MdrStar( vSky, vPixel, float3( 0.046098f, 0.251563f, -0.966743f ), 0.755f, float3( 0.93f, 0.95f, 1.00f ) ); // Denebola
					vSum += MdrStar( vSky, vPixel, float3( 0.397608f, 0.339395f, -0.852478f ), 0.780f, float3( 1.00f, 0.81f, 0.59f ) ); // Algieba
					vSum += MdrStar( vSky, vPixel, float3( 0.186318f, 0.350534f, -0.917830f ), 0.570f, float3( 0.93f, 0.95f, 1.00f ) ); // Zosma
				}
			}
			else if( vPart < 4.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.820722f, -0.564679f, 0.086913f ), 0.907f, float3( 0.68f, 0.79f, 1.00f ) ); // Kaus
					vSum += MdrStar( vSky, vPixel, float3( -0.870553f, -0.443071f, 0.214070f ), 0.795f, float3( 0.68f, 0.79f, 1.00f ) ); // Nunki
					vSum += MdrStar( vSky, vPixel, float3( -0.834885f, -0.498185f, 0.234047f ), 0.559f, float3( 0.93f, 0.95f, 1.00f ) ); // Ascella
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.319840f, -0.730877f, 0.602927f ), 0.974f, float3( 0.68f, 0.79f, 1.00f ) ); // Alnair
					vSum += MdrStar( vSky, vPixel, float3( -0.441407f, -0.836190f, 0.325493f ), 0.855f, float3( 0.68f, 0.79f, 1.00f ) ); // Peacock
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.233559f, -0.494245f, 0.837360f ), 1.424f, float3( 0.93f, 0.95f, 1.00f ) ); // Fomalhaut
				}
			}
			else if( vPart < 5.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.970351f, -0.142629f, 0.195128f ), 2.792f, float3( 0.68f, 0.79f, 1.00f ) ); // Rigel
					vSum += MdrStar( vSky, vPixel, float3( 0.994413f, -0.020942f, 0.103464f ), 1.007f, float3( 0.68f, 0.79f, 1.00f ) ); // Alnilam
					vSum += MdrStar( vSky, vPixel, float3( 0.995900f, -0.033853f, 0.083891f ), 0.955f, float3( 0.68f, 0.79f, 1.00f ) ); // Alnitak
					vSum += MdrStar( vSky, vPixel, float3( 0.984386f, -0.167973f, 0.052623f ), 0.775f, float3( 0.68f, 0.79f, 1.00f ) ); // Saiph
					vSum += MdrStar( vSky, vPixel, float3( 0.992522f, -0.005236f, 0.121954f ), 0.707f, float3( 0.68f, 0.79f, 1.00f ) ); // Mintaka
					vSum += MdrStar( vSky, vPixel, float3( 0.825094f, -0.560205f, 0.073420f ), 0.537f, float3( 0.68f, 0.79f, 1.00f ) ); // Phact
					vSum += MdrStar( vSky, vPixel, float3( 0.945276f, -0.306028f, 0.113136f ), 0.562f, float3( 1.00f, 0.93f, 0.79f ) ); // Arneb
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.223841f, -0.840945f, 0.492654f ), 2.250f, float3( 0.68f, 0.79f, 1.00f ) ); // Achernar
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.179688f, -0.308851f, 0.933983f ), 0.811f, float3( 1.00f, 0.81f, 0.59f ) ); // Diphda
					vSum += MdrStar( vSky, vPixel, float3( 0.084613f, -0.673142f, 0.734657f ), 0.641f, float3( 1.00f, 0.81f, 0.59f ) ); // Ankaa
				}
			}
			else if( vPart < 6.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.769441f, 0.626332f, 0.125174f ), 2.980f, float3( 0.93f, 0.95f, 1.00f ) ); // Vega
					vSum += MdrStar( vSky, vPixel, float3( -0.874885f, 0.154193f, 0.459130f ), 1.849f, float3( 0.93f, 0.95f, 1.00f ) ); // Altair
					vSum += MdrStar( vSky, vPixel, float3( -0.620881f, 0.646257f, 0.443688f ), 0.707f, float3( 1.00f, 0.93f, 0.79f ) ); // Sadr
					vSum += MdrStar( vSky, vPixel, float3( -0.620652f, 0.558759f, 0.550073f ), 0.600f, float3( 1.00f, 0.81f, 0.59f ) ); // Aljanah
					vSum += MdrStar( vSky, vPixel, float3( -0.814974f, 0.468855f, 0.340577f ), 0.406f, float3( 1.00f, 0.81f, 0.59f ) ); // Albireo
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.536249f, 0.710554f, 0.455577f ), 1.342f, float3( 0.93f, 0.95f, 1.00f ) ); // Deneb
					vSum += MdrStar( vSky, vPixel, float3( 0.007942f, 0.999917f, 0.010184f ), 0.833f, float3( 1.00f, 0.93f, 0.79f ) ); // Polaris
					vSum += MdrStar( vSky, vPixel, float3( -0.620881f, 0.646257f, 0.443688f ), 0.707f, float3( 1.00f, 0.93f, 0.79f ) ); // Sadr
					vSum += MdrStar( vSky, vPixel, float3( -0.622582f, 0.782499f, -0.009291f ), 0.707f, float3( 1.00f, 0.81f, 0.59f ) ); // Eltanin
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( -0.550329f, 0.171585f, 0.817127f ), 0.637f, float3( 1.00f, 0.81f, 0.59f ) ); // Enif
					vSum += MdrStar( vSky, vPixel, float3( -0.214267f, 0.470704f, 0.855878f ), 0.624f, float3( 1.00f, 0.69f, 0.47f ) ); // Scheat
					vSum += MdrStar( vSky, vPixel, float3( -0.230423f, 0.262358f, 0.937056f ), 0.600f, float3( 0.68f, 0.79f, 1.00f ) ); // Markab
				}
			}
			else if( vPart < 7.5f )
			{
				if( vAxis < 0.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.991426f, 0.128969f, 0.021027f ), 2.192f, float3( 1.00f, 0.69f, 0.47f ) ); // Betelgeuse
					vSum += MdrStar( vSky, vPixel, float3( 0.894999f, 0.284183f, 0.343827f ), 1.732f, float3( 1.00f, 0.81f, 0.59f ) ); // Aldebaran
					vSum += MdrStar( vSky, vPixel, float3( 0.982390f, 0.110602f, 0.150590f ), 1.040f, float3( 0.68f, 0.79f, 1.00f ) ); // Bellatrix
					vSum += MdrStar( vSky, vPixel, float3( 0.868414f, 0.478845f, 0.128701f ), 1.033f, float3( 0.68f, 0.79f, 1.00f ) ); // Elnath
					vSum += MdrStar( vSky, vPixel, float3( 0.707722f, 0.706489f, 0.001482f ), 0.877f, float3( 0.93f, 0.95f, 1.00f ) ); // Menkalinan
					vSum += MdrStar( vSky, vPixel, float3( 0.992522f, -0.005236f, 0.121954f ), 0.707f, float3( 0.68f, 0.79f, 1.00f ) ); // Mintaka
					vSum += MdrStar( vSky, vPixel, float3( 0.764334f, 0.408490f, 0.498929f ), 0.465f, float3( 0.68f, 0.79f, 1.00f ) ); // Alcyone
					vSum += MdrStar( vSky, vPixel, float3( 0.768330f, 0.407534f, 0.493543f ), 0.283f, float3( 0.68f, 0.79f, 1.00f ) ); // Atlas
					vSum += MdrStar( vSky, vPixel, float3( 0.758669f, 0.408490f, 0.507501f ), 0.270f, float3( 0.68f, 0.79f, 1.00f ) ); // Electra
					vSum += MdrStar( vSky, vPixel, float3( 0.979239f, 0.172445f, 0.106552f ), 0.344f, float3( 0.68f, 0.79f, 1.00f ) ); // Meissa
				}
				else if( vAxis < 1.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.682286f, 0.719340f, 0.130523f ), 2.885f, float3( 1.00f, 0.93f, 0.79f ) ); // Capella
					vSum += MdrStar( vSky, vPixel, float3( 0.501524f, 0.764472f, 0.405040f ), 0.937f, float3( 1.00f, 0.93f, 0.79f ) ); // Mirfak
					vSum += MdrStar( vSky, vPixel, float3( 0.707722f, 0.706489f, 0.001482f ), 0.877f, float3( 0.93f, 0.95f, 1.00f ) ); // Menkalinan
					vSum += MdrStar( vSky, vPixel, float3( 0.007942f, 0.999917f, 0.010184f ), 0.833f, float3( 1.00f, 0.93f, 0.79f ) ); // Polaris
					vSum += MdrStar( vSky, vPixel, float3( 0.552654f, 0.655532f, 0.514637f ), 0.760f, float3( 0.68f, 0.79f, 1.00f ) ); // Algol
					vSum += MdrStar( vSky, vPixel, float3( 0.096926f, 0.834271f, 0.542768f ), 0.702f, float3( 1.00f, 0.81f, 0.59f ) ); // Schedar
					vSum += MdrStar( vSky, vPixel, float3( 0.380480f, 0.673400f, 0.633852f ), 0.693f, float3( 1.00f, 0.81f, 0.59f ) ); // Almach
					vSum += MdrStar( vSky, vPixel, float3( 0.020535f, 0.858513f, 0.512381f ), 0.689f, float3( 0.93f, 0.95f, 1.00f ) ); // Caph
					vSum += MdrStar( vSky, vPixel, float3( 0.119768f, 0.872240f, 0.474187f ), 0.604f, float3( 0.68f, 0.79f, 1.00f ) ); // Navi
					vSum += MdrStar( vSky, vPixel, float3( 0.181516f, 0.868112f, 0.461988f ), 0.527f, float3( 0.93f, 0.95f, 1.00f ) ); // Ruchbah
					vSum += MdrStar( vSky, vPixel, float3( 0.212353f, 0.896254f, 0.389403f ), 0.336f, float3( 0.68f, 0.79f, 1.00f ) ); // Segin
				}
				else if( vAxis < 2.5f )
				{
					vSum += MdrStar( vSky, vPixel, float3( 0.483397f, 0.398109f, 0.779639f ), 0.822f, float3( 1.00f, 0.81f, 0.59f ) ); // Hamal
					vSum += MdrStar( vSky, vPixel, float3( 0.243496f, 0.582407f, 0.775572f ), 0.795f, float3( 1.00f, 0.69f, 0.47f ) ); // Mirach
					vSum += MdrStar( vSky, vPixel, float3( 0.032021f, 0.486183f, 0.873270f ), 0.790f, float3( 0.68f, 0.79f, 1.00f ) ); // Alpheratz
				}
			}
			// END globo_estrellas.py
			return vSum;
		}

		// The map's column over the middle of the night, as an angle around the sky: the sky turns with the map, so a column at
		// the angle a is the direction ( sin a, 0, cos a ). From what CalcGlobeNormal and DayNightFactor do. On the game's own
		// hour, the only clock here that stops when paused: vGlobalTime and FoWTime keep running. One turn per game day, and
		// sine and cosine join at midnight by themselves.
		float MdrNightAngle()
		{
			return atan2( DayNight_Hour_SunDir.y, DayNight_Hour_SunDir.w ) + 6.28318f * ( GMT_OFFSET / MAP_SIZE_X - DayNight_Hour_SunDir.x );
		}

		float3 MdrSkyDir( float vAngle, float vHeight )
		{
			float vFlat = sqrt( saturate( 1.0f - vHeight * vHeight ) );
			return float3( sin( vAngle ) * vFlat, vHeight, cos( vAngle ) * vFlat );
		}

		float3 MdrSpace( float3 vRay, float vPixel )
		{
			// The stars stay still around the Earth: turn the view with the globe, so moving the map moves them.
			float3 vSky = MdrGlobeEarth( vRay );

			// Milky Way: a soft band across the sky.
			float vBand = dot( vSky, float3( -0.1981f, 0.4560f, -0.8677f ) ); // the real pole of the galaxy
			float vCore = saturate( 0.5f + 0.5f * dot( vSky, float3( -0.8734f, -0.4839f, -0.0549f ) ) ); // and its middle, in Sagittarius
			vCore = vCore * vCore * vCore;
			float vDark = vBand / 0.045f; // the dust along its middle
			vBand = saturate( exp( -vBand * vBand * lerp( 47.0f, 23.0f, vCore ) ) * 1.01f - 0.01f );
			float3 vSpace = float3( 0.0f, 0.0f, 0.0f );
			if( vBand > 0.0f ) // performance: over half the sky is far from it
			{
				float vCloud = MdrNoise( vSky * 7.0f ) * 0.41f + MdrNoise( vSky.yzx * 17.0f + 3.0f ) * 0.29f + MdrNoise( vSky.zxy * 41.0f + 7.0f ) * 0.18f + MdrNoise( vSky * 97.0f + 11.0f ) * 0.12f; // with less, it is a few big blots
				vSpace = lerp( float3( 0.31f, 0.34f, 0.47f ), float3( 0.5f, 0.42f, 0.33f ), vCore ) * vBand * vCloud * vCloud * ( 0.17f + 0.29f * vCore );
				vSpace *= 1.0f - 0.6f * exp( -vDark * vDark ) * vCloud;
			}

			// Faint ones at random, more along the Milky Way, and the real bright ones on top.
			float vStars = MdrStars( vSky, 210.0f, 0.93f ) * 0.37f + MdrStars( vSky, 340.0f, 0.88f ) * ( 0.13f + 0.47f * vBand );
			vSpace += float3( 0.95f, 0.97f, 1.0f ) * vStars;
		#ifndef PDX_DIRECTX_9 // its limit is 224 constants per shader and this table needs more
			vSpace += MdrBrightStars( vSky, vPixel );
		#endif

			// The sun and the moon sit in the sky with the stars: moving the map moves them, and they pass behind the globe.
			float3 vSunDir = MdrSkyDir( MdrNightAngle() + 3.14159f, -DayNight_Hour_SunDir.z ); // over the middle of the day
			float vSunDot = saturate( dot( vSky, vSunDir ) );
			vSpace += float3( 1.0f, 0.95f, 0.85f ) * ( smoothstep( 0.99986f, 0.99993f, vSunDot ) * 3.0f + pow( vSunDot, 3400.0f ) * 0.6f + pow( vSunDot, 260.0f ) * 0.07f );

			float3 vMoonDir = MdrSkyDir( MdrNightAngle() + MDR_GLOBE_MOON_APART, DayNight_Hour_SunDir.z + MDR_GLOBE_MOON_HEIGHT ); // on the night side
			// A ball lit by the sun: its phase comes from where both are. Dark seas and craters from noise.
			float3 vMoonEast = normalize( cross( float3( 0.0f, 1.0f, 0.0f ), vMoonDir ) );
			float3 vMoonNorth = cross( vMoonDir, vMoonEast );
			float2 vMoonAt = float2( dot( vSky, vMoonEast ), dot( vSky, vMoonNorth ) ) / MDR_GLOBE_MOON_SIZE;
			float vMoonFar = length( vMoonAt );
			if( vMoonFar < 1.2f && dot( vSky, vMoonDir ) > 0.0f )
			{
				float vMoonDeep = sqrt( saturate( 1.0f - vMoonFar * vMoonFar ) );
				float3 vMoonFace = float3( vMoonAt, vMoonDeep );
				float3 vMoonNormal = vMoonAt.x * vMoonEast + vMoonAt.y * vMoonNorth - vMoonDeep * vMoonDir;
				float vMoonSeas = smoothstep( 0.43f, 0.61f, MdrNoise( vMoonFace * 2.1f + 7.3f ) * 0.7f + MdrNoise( vMoonFace * 5.7f + 2.9f ) * 0.3f );
				float vMoonLight = smoothstep( -0.04f, 0.31f, dot( vMoonNormal, vSunDir ) );
				float vMoonTone = lerp( 0.57f, 0.29f, vMoonSeas ) * ( 0.83f + 0.33f * MdrNoise( vMoonFace * 17.0f ) );
				float vMoonSoft = vPixel / MDR_GLOBE_MOON_SIZE;
				vSpace = lerp( vSpace, float3( 0.97f, 0.95f, 0.9f ) * vMoonTone * ( 0.03f + vMoonLight ), 1.0f - smoothstep( 1.0f - vMoonSoft, 1.0f + vMoonSoft, vMoonFar ) );
			}

			return vSpace;
		}

		// What fills the holes past the map's last rows: a plateau of ice with a cliff around it. vBall is the point of the sphere
		// this pixel shows, already on the Earth's axes, and vFrom the camera from the middle of the globe, in radii.
		float3 MdrPoleIce( float3 vBall, float3 vFrom, float3 vRay, float3 vSea )
		{
			float vShow = smoothstep( MDR_GLOBE_ICE_SHOW, MDR_GLOBE_ICE_FULL, MdrGlobeBend() );
			float2 vEnd = vBall.y > 0.0f ? MDR_GLOBE_END_NORTH : MDR_GLOBE_END_SOUTH;
			float vRim = asin( MdrTanh( abs( MdrGlobeSheetHeight( vEnd.x, vEnd.y, max( MdrGlobeBend(), MDR_GLOBE_MIN_ROLL ) ) ) ) );
			float vIn = asin( min( abs( vBall.y ), 1.0f ) ) - vRim;
			if( vShow <= 0.0f || vIn < -0.01f ) // the sphere also shows where the game does not draw the map
				return vSea;

			// Where the same view meets the top of the ice. If that is still outside the hole, what it sees is the cliff.
			float vHigh = 1.0f + MDR_GLOBE_ICE_HEIGHT * vShow;
			float vAlong = dot( vFrom, vRay );
			float vHalf = sqrt( max( vAlong * vAlong - dot( vFrom, vFrom ) + vHigh * vHigh, 0.0f ) );
			float3 vTop = MdrGlobeEarth( ( vFrom + vRay * ( -vAlong - vHalf ) ) / vHigh );
			float2 vAround = normalize( vTop.xz + float2( 0.00001f, 0.0f ) );
			float vBroken = MdrNoise( float3( vAround * 23.0f, 3.0f ) ) * 0.6f + MdrNoise( float3( vAround * 71.0f, 9.0f ) ) * 0.4f;
			float vOver = asin( min( abs( vTop.y ), 1.0f ) ) - vRim - 0.013f * vBroken * vShow; // the top's edge is uneven
			float vUp = saturate( vIn / max( vIn - vOver, 0.0001f ) ); // along the cliff, 0 at its foot and 1 at its edge

			float vStreaks = MdrNoise( float3( vAround * 131.0f, vUp * 1.3f ) ) * 0.6f + MdrNoise( float3( vAround * 317.0f, vUp * 2.7f ) ) * 0.4f;
			float3 vIce = MDR_GLOBE_ICE_WALL * ( 0.47f + 0.53f * vUp + 0.43f * ( vStreaks - 0.5f ) + 0.57f * smoothstep( 0.83f, 1.0f, vUp ) );
			float vOnTop = smoothstep( -0.0011f, 0.0011f, vOver );
			if( vOnTop > 0.0f )
			{
				// Soft patches and a little relief. Each layer is turned from the one before, or the grid of the noise shows.
				float2 vSoft = MdrNoiseSlope( vTop.yzx * 29.0f + 5.0f, float3( 0.0f, 0.57f, 0.83f ) );
				float2 vGrain = MdrNoiseSlope( vTop.zxy * 83.0f + 9.0f, float3( 0.57f, 0.83f, 0.0f ) );
				float vPatch = MdrNoise( vTop * 11.0f ) * 0.47f + vSoft.x * 0.29f + vGrain.x * 0.15f + MdrNoise( vTop * 211.0f + 13.0f ) * 0.09f;
				float vTone = 0.71f + 0.57f * vPatch + 0.047f * clamp( vSoft.y + 0.7f * vGrain.y, -2.0f, 2.0f );
				vIce = lerp( vIce, MDR_GLOBE_ICE_COLOR * vTone, vOnTop );
			}
			return lerp( vSea, vIce, vShow );
		}

		// Space around the globe and, in a, how much of a sphere behind the map covers it. The game adds a glow to what goes out
		// with an alpha of 1, as the sky does, so that sphere goes out with 0, like the terrain, and their colors match.
		float4 MdrSpaceAndGlobe( float3 vRay )
		{
			float vPixel = max( length( fwidth( vRay ) ) * 0.6f, 0.0002f );
			float vBend = MdrGlobeBend();
			float3 vCenter = MdrGlobeCenter();
			float vRadius = WATER_HEIGHT - vCenter.y;
			float vAlong = dot( vCenter - vCamPos, vRay );
			float vMiss = length( vCamPos + vRay * vAlong - vCenter );
			float vCover = vAlong > 0.0f ? saturate( ( vBend - 0.05f ) / 0.2f ) * saturate( ( vRadius - vMiss ) / 3.0f ) : 0.0f;

			float3 vOut = float3( 0.0f, 0.0f, 0.0f );
			if( vCover < 1.0f ) // performance: the globe hides most of the sky, and the stars are the expensive part
			{
				vOut = MdrSpace( vRay, vPixel );
				// The atmosphere glows around the globe, only once it is one.
				float vHalo = saturate( 1.0f - ( vMiss - vRadius ) / ( vRadius * MDR_GLOBE_HALO_WIDTH ) );
				vOut = lerp( vOut, MDR_GLOBE_AIR_COLOR, saturate( ( vBend - 0.75f ) / 0.25f ) * vHalo * vHalo * MDR_GLOBE_HALO_STRENGTH );
			}
			// The sphere shows past the map's rows (84 N, 76 S), where there is ice, and wherever the game does not draw the map.
			if( vCover > 0.0f )
			{
				float3 vNormal = ( vCamPos + vRay * ( vAlong - sqrt( max( vRadius * vRadius - vMiss * vMiss, 0.0f ) ) ) - vCenter ) / vRadius;
				float3 vEarth = MdrGlobeEarth( vNormal );
				float3 vBall = MdrPoleIce( vEarth, ( vCamPos - vCenter ) / vRadius, vRay, MDR_GLOBE_SEA_COLOR * 0.6f );
				float vNight = saturate( 0.5f - dot( vNormal, MdrGlobeSunDir() ) * 50.0f ) * vFoWOpacity_FoWTime_SnowMudFade_MaxGameSpeed.w;
				vBall = lerp( vBall, NightifyColor( vBall, BORDER_NIGHT_DESATURATION_MAX ), vNight * NIGHT_OPACITY );
				float vEdge = 1.0f - saturate( dot( vNormal, -vRay ) );
				vBall = lerp( vBall, MDR_GLOBE_AIR_COLOR, vBend * vEdge * vEdge * vEdge * MDR_GLOBE_ATMOSPHERE );
				vOut = lerp( vOut, vBall, vCover );
			}
			return float4( vOut, vCover );
		}

		float4 main( VS_OUTPUT_SKY Input ) : PDX_COLOR
		{
			float3 color = texCUBE( ReflectionCubeMap, normalize( Input.pos - vCamPos ) ).rgb;
			float3 fog = ApplyDistanceFog( color.rgb, Input.pos );
		
			color = lerp( fog, color, max( saturate( Input.pos.y / 300.0f ), NegFogMultiplier ) );
			float vSpaceFade = MDR_GLOBE_ON * smoothstep( MDR_GLOBE_SPACE_FROM, MDR_GLOBE_SPACE_FULL, vCamPos.y ); // Realpolitik: globe
			float vGlow = 1.0f;
			if( vSpaceFade > 0.0f )
			{
				float4 vSpace = MdrSpaceAndGlobe( normalize( Input.pos - vCamPos ) );
				color = lerp( color, vSpace.rgb, vSpaceFade );
				vGlow = 1.0f - vSpace.a * vSpaceFade;
			}
			return float4( color, vGlow );
		}
		
		
	]]
}


BlendState BlendState
{
	BlendEnable = no
	AlphaTest = no
}


Effect sky
{
	VertexShader = "VertexShader"
	PixelShader = "PixelShader"
}

